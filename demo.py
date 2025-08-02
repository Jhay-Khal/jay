#!/usr/bin/env python3
"""
Blockchain Implementation Demo

This script demonstrates a complete blockchain implementation with:
- Proof-of-work mining
- Digital signatures and transaction validation
- Wallet functionality
- Peer-to-peer network simulation
- Block creation and validation
"""

import time
import json
from blockchain import Blockchain, Transaction
from wallet import Wallet, WalletManager
from network import Network, Node


def print_separator(title: str):
    """Print a formatted separator"""
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)


def print_blockchain_info(blockchain: Blockchain):
    """Print blockchain information"""
    info = blockchain.get_chain_info()
    print(f"Blockchain Length: {info['length']}")
    print(f"Mining Difficulty: {info['difficulty']}")
    print(f"Pending Transactions: {info['pending_transactions']}")
    print(f"Latest Block Hash: {info['latest_block_hash'][:20]}...")


def print_wallet_info(wallet: Wallet, blockchain: Blockchain):
    """Print wallet information"""
    balance = wallet.get_balance(blockchain)
    print(f"Wallet: {wallet.name}")
    print(f"Address: {wallet.address[:30]}...")
    print(f"Balance: {balance} coins")


def demo_basic_blockchain():
    """Demonstrate basic blockchain functionality"""
    print_separator("BASIC BLOCKCHAIN DEMO")
    
    # Create blockchain
    blockchain = Blockchain()
    print("✓ Created new blockchain")
    print_blockchain_info(blockchain)
    
    # Create wallets
    wallet_manager = WalletManager()
    alice = wallet_manager.create_wallet("Alice")
    bob = wallet_manager.create_wallet("Bob")
    miner = wallet_manager.create_wallet("Miner")
    
    print(f"\n✓ Created wallets:")
    print_wallet_info(alice, blockchain)
    print_wallet_info(bob, blockchain)
    print_wallet_info(miner, blockchain)
    
    # Mine first block to give miner some coins
    print(f"\n⛏️  Mining first block...")
    blockchain.mine_pending_transactions(miner.address)
    print("✓ First block mined!")
    print_blockchain_info(blockchain)
    print_wallet_info(miner, blockchain)
    
    return blockchain, alice, bob, miner


def demo_transactions(blockchain: Blockchain, alice: Wallet, bob: Wallet, miner: Wallet):
    """Demonstrate transaction functionality"""
    print_separator("TRANSACTION DEMO")
    
    # Miner sends coins to Alice
    print("💸 Miner sending 5 coins to Alice...")
    tx1 = miner.create_transaction(alice.address, 5.0)
    blockchain.add_transaction(tx1)
    
    # Mine block with transaction
    print("⛏️  Mining block with transaction...")
    blockchain.mine_pending_transactions(miner.address)
    
    print("✓ Transaction completed!")
    print_wallet_info(alice, blockchain)
    print_wallet_info(miner, blockchain)
    
    # Alice sends coins to Bob
    print("\n💸 Alice sending 2 coins to Bob...")
    tx2 = alice.create_transaction(bob.address, 2.0)
    blockchain.add_transaction(tx2)
    
    # Mine block
    print("⛏️  Mining block...")
    blockchain.mine_pending_transactions(miner.address)
    
    print("✓ Transaction completed!")
    print_wallet_info(alice, blockchain)
    print_wallet_info(bob, blockchain)
    print_wallet_info(miner, blockchain)


def demo_transaction_validation(blockchain: Blockchain, alice: Wallet, bob: Wallet):
    """Demonstrate transaction validation"""
    print_separator("TRANSACTION VALIDATION DEMO")
    
    # Try to send more than available balance
    print("❌ Attempting invalid transaction (insufficient funds)...")
    try:
        invalid_tx = alice.create_transaction(bob.address, 100.0)  # Alice doesn't have 100 coins
        blockchain.add_transaction(invalid_tx)
        print("ERROR: Invalid transaction was accepted!")
    except ValueError as e:
        print(f"✓ Transaction rejected: {e}")
    
    # Validate blockchain integrity
    print("\n🔍 Validating blockchain integrity...")
    is_valid = blockchain.is_chain_valid()
    print(f"✓ Blockchain is valid: {is_valid}")


def demo_network_simulation():
    """Demonstrate network functionality"""
    print_separator("NETWORK SIMULATION DEMO")
    
    # Create network
    network = Network()
    
    # Add nodes
    node1 = network.add_node("Node1")
    node2 = network.add_node("Node2")
    node3 = network.add_node("Node3")
    
    print("✓ Created 3 network nodes")
    
    # Connect nodes
    network.connect_nodes("Node1", "Node2")
    network.connect_nodes("Node2", "Node3")
    
    print("✓ Connected nodes in chain: Node1 <-> Node2 <-> Node3")
    
    # Create wallets for network demo
    wallet_manager = WalletManager()
    network_alice = wallet_manager.create_wallet("NetworkAlice")
    network_bob = wallet_manager.create_wallet("NetworkBob")
    
    # Start mining on Node1
    print("\n⛏️  Starting mining on Node1...")
    node1.start_mining(network_alice.address)
    
    # Wait a bit for initial mining to give Alice some coins
    time.sleep(3)
    
    # Create and broadcast transaction (Alice should now have mining rewards)
    print("💸 Broadcasting transaction across network...")
    alice_balance = node1.blockchain.get_balance(network_alice.address)
    if alice_balance >= 3.0:
        tx = network_alice.create_transaction(network_bob.address, 3.0)
        node2.broadcast_transaction(tx)
    else:
        print(f"Alice balance ({alice_balance}) insufficient, creating smaller transaction...")
        if alice_balance > 1.0:
            tx = network_alice.create_transaction(network_bob.address, 1.0)
            node2.broadcast_transaction(tx)
        else:
            print("Skipping transaction due to insufficient balance")
    
    # Wait for mining and propagation
    print("⏳ Waiting for mining and network propagation...")
    time.sleep(5)
    
    # Stop mining
    node1.stop_mining()
    
    # Check network stats
    print("\n📊 Network Statistics:")
    stats = network.get_network_stats()
    for node_id, info in stats['nodes'].items():
        print(f"{node_id}: {info['blockchain_length']} blocks, {info['messages_received']} messages")
    
    # Verify all nodes have same blockchain length
    lengths = [info['blockchain_length'] for info in stats['nodes'].values()]
    if len(set(lengths)) == 1:
        print("✓ All nodes synchronized!")
    else:
        print("❌ Nodes not synchronized")
    
    return network


def demo_mining_competition():
    """Demonstrate mining competition between nodes"""
    print_separator("MINING COMPETITION DEMO")
    
    # Create network with multiple miners
    network = Network()
    miner1 = network.add_node("Miner1")
    miner2 = network.add_node("Miner2")
    miner3 = network.add_node("Miner3")
    
    # Create full mesh network
    network.create_mesh_network()
    print("✓ Created mesh network with 3 miners")
    
    # Create wallets
    wallet_manager = WalletManager()
    user1 = wallet_manager.create_wallet("User1")
    user2 = wallet_manager.create_wallet("User2")
    mining_wallet1 = wallet_manager.create_wallet("MiningWallet1")
    mining_wallet2 = wallet_manager.create_wallet("MiningWallet2")
    mining_wallet3 = wallet_manager.create_wallet("MiningWallet3")
    
    # Start mining on all nodes
    print("⛏️  Starting competitive mining...")
    miner1.start_mining(mining_wallet1.address)
    miner2.start_mining(mining_wallet2.address)
    miner3.start_mining(mining_wallet3.address)
    
    # Wait for initial blocks to give wallets some coins
    print("⏳ Waiting for initial mining rewards...")
    time.sleep(5)
    
    # Create multiple transactions
    print("💸 Creating multiple transactions...")
    for i in range(3):
        try:
            if i % 2 == 0:
                balance = miner1.blockchain.get_balance(mining_wallet1.address)
                if balance >= 1.0:
                    tx = mining_wallet1.create_transaction(user1.address, 1.0)
                    miner1.broadcast_transaction(tx)
                    print(f"Transaction {i+1}: MiningWallet1 -> User1 (1.0 coins)")
                else:
                    print(f"Skipping transaction {i+1}: insufficient balance")
            else:
                balance = miner2.blockchain.get_balance(mining_wallet2.address)
                if balance >= 1.0:
                    tx = mining_wallet2.create_transaction(user2.address, 1.0)
                    miner2.broadcast_transaction(tx)
                    print(f"Transaction {i+1}: MiningWallet2 -> User2 (1.0 coins)")
                else:
                    print(f"Skipping transaction {i+1}: insufficient balance")
            time.sleep(1)
        except Exception as e:
            print(f"Error creating transaction {i+1}: {e}")
    
    # Let mining continue
    print("⏳ Mining competition in progress...")
    time.sleep(8)
    
    # Stop all mining
    miner1.stop_mining()
    miner2.stop_mining()
    miner3.stop_mining()
    
    # Check results
    print("\n🏆 Mining Competition Results:")
    stats = network.get_network_stats()
    for node_id, info in stats['nodes'].items():
        print(f"{node_id}: {info['blockchain_length']} blocks")
    
    # Check balances
    print("\n💰 Final Balances:")
    blockchain = miner1.blockchain  # All should be synchronized
    print(f"MiningWallet1: {blockchain.get_balance(mining_wallet1.address)} coins")
    print(f"MiningWallet2: {blockchain.get_balance(mining_wallet2.address)} coins")
    print(f"MiningWallet3: {blockchain.get_balance(mining_wallet3.address)} coins")
    print(f"User1: {blockchain.get_balance(user1.address)} coins")
    print(f"User2: {blockchain.get_balance(user2.address)} coins")


def demo_blockchain_analysis(blockchain: Blockchain):
    """Demonstrate blockchain analysis"""
    print_separator("BLOCKCHAIN ANALYSIS")
    
    print(f"📊 Blockchain Statistics:")
    print(f"Total Blocks: {len(blockchain.chain)}")
    
    total_transactions = sum(len(block.transactions) for block in blockchain.chain)
    print(f"Total Transactions: {total_transactions}")
    
    # Analyze transaction volume
    transaction_volume = 0
    for block in blockchain.chain:
        for tx in block.transactions:
            if tx.sender != "Genesis":
                transaction_volume += tx.amount
    
    print(f"Total Transaction Volume: {transaction_volume} coins")
    
    # Show block details
    print(f"\n📋 Block Details:")
    for i, block in enumerate(blockchain.chain[-3:], start=max(0, len(blockchain.chain)-3)):
        print(f"Block {i}:")
        print(f"  Hash: {block.hash[:30]}...")
        print(f"  Transactions: {len(block.transactions)}")
        print(f"  Nonce: {block.nonce}")
        print(f"  Timestamp: {time.ctime(block.timestamp)}")


def main():
    """Main demo function"""
    print("🚀 BLOCKCHAIN IMPLEMENTATION DEMO")
    print("This demo showcases a complete blockchain with proof-of-work,")
    print("transactions, wallets, and network simulation.")
    
    # Basic blockchain demo
    blockchain, alice, bob, miner = demo_basic_blockchain()
    
    # Transaction demo
    demo_transactions(blockchain, alice, bob, miner)
    
    # Validation demo
    demo_transaction_validation(blockchain, alice, bob)
    
    # Network simulation
    network = demo_network_simulation()
    
    # Mining competition
    demo_mining_competition()
    
    # Blockchain analysis
    demo_blockchain_analysis(blockchain)
    
    print_separator("DEMO COMPLETED")
    print("✅ All blockchain features demonstrated successfully!")
    print("\nKey Features Showcased:")
    print("• Proof-of-work mining with adjustable difficulty")
    print("• Digital signatures and transaction validation")
    print("• Wallet creation and management")
    print("• Peer-to-peer network simulation")
    print("• Blockchain synchronization")
    print("• Mining competition and rewards")
    print("• Transaction history and balance tracking")
    print("• Blockchain integrity validation")


if __name__ == "__main__":
    main()