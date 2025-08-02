import json
import time
import threading
from typing import List, Dict, Callable
from dataclasses import dataclass
from blockchain import Blockchain, Block, Transaction
import copy


@dataclass
class NetworkMessage:
    """Represents a message in the network"""
    message_type: str
    data: dict
    sender_id: str
    timestamp: float
    message_id: str


class Node:
    """Represents a node in the blockchain network"""
    
    def __init__(self, node_id: str, blockchain: Blockchain = None):
        self.node_id = node_id
        self.blockchain = blockchain or Blockchain()
        self.peers: List['Node'] = []
        self.message_handlers: Dict[str, Callable] = {}
        self.message_history: List[NetworkMessage] = []
        self.is_mining = False
        
        # Register default message handlers
        self.register_handler('new_transaction', self.handle_new_transaction)
        self.register_handler('new_block', self.handle_new_block)
        self.register_handler('request_chain', self.handle_chain_request)
        self.register_handler('chain_response', self.handle_chain_response)
        self.register_handler('sync_request', self.handle_sync_request)
    
    def register_handler(self, message_type: str, handler: Callable):
        """Register a message handler"""
        self.message_handlers[message_type] = handler
    
    def connect_peer(self, peer: 'Node'):
        """Connect to another node"""
        if peer not in self.peers:
            self.peers.append(peer)
            peer.peers.append(self)
            print(f"Node {self.node_id} connected to {peer.node_id}")
    
    def disconnect_peer(self, peer: 'Node'):
        """Disconnect from a peer"""
        if peer in self.peers:
            self.peers.remove(peer)
            peer.peers.remove(self)
            print(f"Node {self.node_id} disconnected from {peer.node_id}")
    
    def broadcast_message(self, message_type: str, data: dict):
        """Broadcast a message to all peers"""
        message = NetworkMessage(
            message_type=message_type,
            data=data,
            sender_id=self.node_id,
            timestamp=time.time(),
            message_id=f"{self.node_id}_{int(time.time() * 1000000)}"
        )
        
        self.message_history.append(message)
        
        for peer in self.peers:
            peer.receive_message(message)
    
    def send_message(self, peer: 'Node', message_type: str, data: dict):
        """Send a message to a specific peer"""
        message = NetworkMessage(
            message_type=message_type,
            data=data,
            sender_id=self.node_id,
            timestamp=time.time(),
            message_id=f"{self.node_id}_{int(time.time() * 1000000)}"
        )
        
        peer.receive_message(message)
    
    def receive_message(self, message: NetworkMessage):
        """Receive and process a message"""
        # Avoid processing our own messages
        if message.sender_id == self.node_id:
            return
        
        # Check if we've already processed this message
        for msg in self.message_history:
            if msg.message_id == message.message_id:
                return
        
        self.message_history.append(message)
        
        # Handle the message
        if message.message_type in self.message_handlers:
            try:
                self.message_handlers[message.message_type](message)
            except Exception as e:
                print(f"Error handling message {message.message_type} on node {self.node_id}: {e}")
        
        # Forward message to other peers (flooding protocol)
        for peer in self.peers:
            if peer.node_id != message.sender_id:
                peer.receive_message(message)
    
    def handle_new_transaction(self, message: NetworkMessage):
        """Handle new transaction message"""
        try:
            tx_data = message.data
            transaction = Transaction(
                sender=tx_data['sender'],
                recipient=tx_data['recipient'],
                amount=tx_data['amount'],
                timestamp=tx_data['timestamp'],
                signature=tx_data.get('signature')
            )
            
            self.blockchain.add_transaction(transaction)
            print(f"Node {self.node_id} received new transaction: {transaction.amount} from {transaction.sender[:10]}...")
        except Exception as e:
            print(f"Node {self.node_id} failed to process transaction: {e}")
    
    def handle_new_block(self, message: NetworkMessage):
        """Handle new block message"""
        try:
            block_data = message.data
            
            # Reconstruct transactions
            transactions = []
            for tx_data in block_data['transactions']:
                transaction = Transaction(
                    sender=tx_data['sender'],
                    recipient=tx_data['recipient'],
                    amount=tx_data['amount'],
                    timestamp=tx_data['timestamp'],
                    signature=tx_data.get('signature')
                )
                transactions.append(transaction)
            
            # Create block
            new_block = Block(
                index=block_data['index'],
                timestamp=block_data['timestamp'],
                transactions=transactions,
                previous_hash=block_data['previous_hash'],
                nonce=block_data['nonce'],
                hash=block_data['hash']
            )
            
            # Validate and add block
            if self.validate_and_add_block(new_block):
                print(f"Node {self.node_id} accepted new block {new_block.index}")
            else:
                print(f"Node {self.node_id} rejected block {new_block.index}")
                
        except Exception as e:
            print(f"Node {self.node_id} failed to process block: {e}")
    
    def handle_chain_request(self, message: NetworkMessage):
        """Handle blockchain request"""
        chain_data = {
            'chain': [self.block_to_dict(block) for block in self.blockchain.chain],
            'length': len(self.blockchain.chain)
        }
        
        # Find the requesting peer and send response
        requesting_peer = None
        for peer in self.peers:
            if peer.node_id == message.sender_id:
                requesting_peer = peer
                break
        
        if requesting_peer:
            self.send_message(requesting_peer, 'chain_response', chain_data)
    
    def handle_chain_response(self, message: NetworkMessage):
        """Handle blockchain response"""
        try:
            received_chain_data = message.data
            received_length = received_chain_data['length']
            
            if received_length > len(self.blockchain.chain):
                print(f"Node {self.node_id} found longer chain, attempting to sync...")
                self.sync_blockchain(received_chain_data['chain'])
        except Exception as e:
            print(f"Node {self.node_id} failed to process chain response: {e}")
    
    def handle_sync_request(self, message: NetworkMessage):
        """Handle sync request"""
        self.request_blockchain_sync()
    
    def validate_and_add_block(self, new_block: Block) -> bool:
        """Validate and add a new block to the chain"""
        # Check if block index is correct
        if new_block.index != len(self.blockchain.chain):
            return False
        
        # Check if previous hash matches
        if new_block.previous_hash != self.blockchain.get_latest_block().hash:
            return False
        
        # Validate block hash
        if new_block.hash != new_block.calculate_hash():
            return False
        
        # Validate all transactions
        for transaction in new_block.transactions:
            if not transaction.is_valid():
                return False
        
        # Add block to chain
        self.blockchain.chain.append(new_block)
        self.blockchain.update_balances()
        
        # Clear pending transactions that are now in the block
        for tx in new_block.transactions:
            if tx in self.blockchain.pending_transactions:
                self.blockchain.pending_transactions.remove(tx)
        
        return True
    
    def block_to_dict(self, block: Block) -> dict:
        """Convert block to dictionary for network transmission"""
        return {
            'index': block.index,
            'timestamp': block.timestamp,
            'transactions': [tx.to_dict() for tx in block.transactions],
            'previous_hash': block.previous_hash,
            'nonce': block.nonce,
            'hash': block.hash
        }
    
    def sync_blockchain(self, received_chain_data: List[dict]):
        """Sync blockchain with received chain"""
        try:
            # Reconstruct the received chain
            new_chain = []
            for block_data in received_chain_data:
                transactions = []
                for tx_data in block_data['transactions']:
                    transaction = Transaction(
                        sender=tx_data['sender'],
                        recipient=tx_data['recipient'],
                        amount=tx_data['amount'],
                        timestamp=tx_data['timestamp'],
                        signature=tx_data.get('signature')
                    )
                    transactions.append(transaction)
                
                block = Block(
                    index=block_data['index'],
                    timestamp=block_data['timestamp'],
                    transactions=transactions,
                    previous_hash=block_data['previous_hash'],
                    nonce=block_data['nonce'],
                    hash=block_data['hash']
                )
                new_chain.append(block)
            
            # Create a temporary blockchain to validate
            temp_blockchain = Blockchain()
            temp_blockchain.chain = new_chain
            
            if temp_blockchain.is_chain_valid():
                self.blockchain.chain = new_chain
                self.blockchain.update_balances()
                print(f"Node {self.node_id} successfully synced blockchain")
            else:
                print(f"Node {self.node_id} rejected invalid chain")
                
        except Exception as e:
            print(f"Node {self.node_id} failed to sync blockchain: {e}")
    
    def request_blockchain_sync(self):
        """Request blockchain from peers"""
        if self.peers:
            self.broadcast_message('request_chain', {})
    
    def start_mining(self, mining_address: str):
        """Start mining process"""
        if self.is_mining:
            return
        
        self.is_mining = True
        
        def mine():
            while self.is_mining:
                if self.blockchain.pending_transactions:
                    print(f"Node {self.node_id} starting to mine...")
                    
                    # Mine the block
                    self.blockchain.mine_pending_transactions(mining_address)
                    
                    # Broadcast the new block
                    latest_block = self.blockchain.get_latest_block()
                    self.broadcast_message('new_block', self.block_to_dict(latest_block))
                    
                    print(f"Node {self.node_id} mined and broadcast block {latest_block.index}")
                
                time.sleep(1)  # Check for new transactions every second
        
        mining_thread = threading.Thread(target=mine)
        mining_thread.daemon = True
        mining_thread.start()
    
    def stop_mining(self):
        """Stop mining process"""
        self.is_mining = False
    
    def broadcast_transaction(self, transaction: Transaction):
        """Broadcast a transaction to the network"""
        self.blockchain.add_transaction(transaction)
        self.broadcast_message('new_transaction', transaction.to_dict())
    
    def get_network_info(self) -> dict:
        """Get network information"""
        return {
            'node_id': self.node_id,
            'peers': [peer.node_id for peer in self.peers],
            'blockchain_length': len(self.blockchain.chain),
            'pending_transactions': len(self.blockchain.pending_transactions),
            'is_mining': self.is_mining,
            'messages_received': len(self.message_history)
        }


class Network:
    """Manages the entire blockchain network"""
    
    def __init__(self):
        self.nodes: Dict[str, Node] = {}
    
    def add_node(self, node_id: str) -> Node:
        """Add a new node to the network"""
        if node_id in self.nodes:
            raise ValueError(f"Node {node_id} already exists")
        
        node = Node(node_id)
        self.nodes[node_id] = node
        return node
    
    def remove_node(self, node_id: str):
        """Remove a node from the network"""
        if node_id not in self.nodes:
            return
        
        node = self.nodes[node_id]
        
        # Disconnect from all peers
        for peer in node.peers.copy():
            node.disconnect_peer(peer)
        
        del self.nodes[node_id]
    
    def connect_nodes(self, node_id1: str, node_id2: str):
        """Connect two nodes"""
        if node_id1 in self.nodes and node_id2 in self.nodes:
            self.nodes[node_id1].connect_peer(self.nodes[node_id2])
    
    def create_mesh_network(self):
        """Connect all nodes to each other (full mesh)"""
        node_list = list(self.nodes.values())
        for i, node1 in enumerate(node_list):
            for node2 in node_list[i+1:]:
                node1.connect_peer(node2)
    
    def get_network_stats(self) -> dict:
        """Get network statistics"""
        total_connections = sum(len(node.peers) for node in self.nodes.values()) // 2
        
        return {
            'total_nodes': len(self.nodes),
            'total_connections': total_connections,
            'nodes': {node_id: node.get_network_info() for node_id, node in self.nodes.items()}
        }