import hashlib
import json
import time
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
import ecdsa
from ecdsa import SigningKey, VerifyingKey, SECP256k1
import base64


@dataclass
class Transaction:
    """Represents a transaction in the blockchain"""
    sender: str
    recipient: str
    amount: float
    timestamp: float
    signature: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Convert transaction to dictionary"""
        return asdict(self)
    
    def calculate_hash(self) -> str:
        """Calculate hash of transaction data (excluding signature)"""
        tx_data = {
            'sender': self.sender,
            'recipient': self.recipient,
            'amount': self.amount,
            'timestamp': self.timestamp
        }
        tx_string = json.dumps(tx_data, sort_keys=True)
        return hashlib.sha256(tx_string.encode()).hexdigest()
    
    def sign_transaction(self, private_key: SigningKey):
        """Sign the transaction with private key"""
        if self.sender == "Genesis":
            return  # Genesis transactions don't need signatures
        
        tx_hash = self.calculate_hash()
        signature = private_key.sign(tx_hash.encode())
        self.signature = base64.b64encode(signature).decode()
    
    def is_valid(self) -> bool:
        """Validate transaction signature"""
        if self.sender == "Genesis":
            return True
        
        if not self.signature:
            return False
        
        try:
            # Decode public key from sender address
            public_key_bytes = base64.b64decode(self.sender)
            public_key = VerifyingKey.from_string(public_key_bytes, curve=SECP256k1)
            
            # Verify signature
            signature_bytes = base64.b64decode(self.signature)
            tx_hash = self.calculate_hash()
            public_key.verify(signature_bytes, tx_hash.encode())
            return True
        except Exception:
            return False


@dataclass
class Block:
    """Represents a block in the blockchain"""
    index: int
    timestamp: float
    transactions: List[Transaction]
    previous_hash: str
    nonce: int = 0
    hash: str = ""
    
    def calculate_hash(self) -> str:
        """Calculate hash of the block"""
        block_data = {
            'index': self.index,
            'timestamp': self.timestamp,
            'transactions': [tx.to_dict() for tx in self.transactions],
            'previous_hash': self.previous_hash,
            'nonce': self.nonce
        }
        block_string = json.dumps(block_data, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty: int):
        """Mine the block using proof-of-work"""
        target = "0" * difficulty
        print(f"Mining block {self.index}...")
        
        start_time = time.time()
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
            
            # Progress indicator
            if self.nonce % 10000 == 0:
                print(f"Nonce: {self.nonce}, Hash: {self.hash}")
        
        end_time = time.time()
        print(f"Block mined: {self.hash}")
        print(f"Mining time: {end_time - start_time:.2f} seconds")
        print(f"Nonce: {self.nonce}")


class Blockchain:
    """Main blockchain class"""
    
    def __init__(self):
        self.chain: List[Block] = []
        self.difficulty = 4  # Mining difficulty
        self.pending_transactions: List[Transaction] = []
        self.mining_reward = 10
        self.balances: Dict[str, float] = {}
        
        # Create genesis block
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the chain"""
        genesis_transaction = Transaction(
            sender="Genesis",
            recipient="Genesis",
            amount=0,
            timestamp=time.time()
        )
        
        genesis_block = Block(
            index=0,
            timestamp=time.time(),
            transactions=[genesis_transaction],
            previous_hash="0"
        )
        
        genesis_block.hash = genesis_block.calculate_hash()
        self.chain.append(genesis_block)
    
    def get_latest_block(self) -> Block:
        """Get the latest block in the chain"""
        return self.chain[-1]
    
    def add_transaction(self, transaction: Transaction):
        """Add a transaction to pending transactions"""
        if not transaction.is_valid():
            raise ValueError("Invalid transaction")
        
        # Check if sender has sufficient balance (except for mining rewards)
        if transaction.sender != "Genesis":
            sender_balance = self.get_balance(transaction.sender)
            if sender_balance < transaction.amount:
                raise ValueError("Insufficient balance")
        
        self.pending_transactions.append(transaction)
    
    def mine_pending_transactions(self, mining_reward_address: str):
        """Mine pending transactions and add to blockchain"""
        # Add mining reward transaction
        reward_transaction = Transaction(
            sender="Genesis",
            recipient=mining_reward_address,
            amount=self.mining_reward,
            timestamp=time.time()
        )
        
        self.pending_transactions.append(reward_transaction)
        
        # Create new block
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            transactions=self.pending_transactions.copy(),
            previous_hash=self.get_latest_block().hash
        )
        
        # Mine the block
        new_block.mine_block(self.difficulty)
        
        # Add block to chain and update balances
        self.chain.append(new_block)
        self.update_balances()
        
        # Clear pending transactions
        self.pending_transactions = []
    
    def update_balances(self):
        """Update balance tracking from all transactions"""
        self.balances = {}
        
        for block in self.chain:
            for transaction in block.transactions:
                if transaction.sender != "Genesis":
                    if transaction.sender not in self.balances:
                        self.balances[transaction.sender] = 0
                    self.balances[transaction.sender] -= transaction.amount
                
                if transaction.recipient not in self.balances:
                    self.balances[transaction.recipient] = 0
                self.balances[transaction.recipient] += transaction.amount
    
    def get_balance(self, address: str) -> float:
        """Get balance for a given address"""
        return self.balances.get(address, 0)
    
    def is_chain_valid(self) -> bool:
        """Validate the entire blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check if current block hash is valid
            if current_block.hash != current_block.calculate_hash():
                print(f"Invalid hash at block {i}")
                return False
            
            # Check if block points to previous block
            if current_block.previous_hash != previous_block.hash:
                print(f"Invalid previous hash at block {i}")
                return False
            
            # Validate all transactions in the block
            for transaction in current_block.transactions:
                if not transaction.is_valid():
                    print(f"Invalid transaction in block {i}")
                    return False
        
        return True
    
    def get_chain_info(self) -> Dict:
        """Get blockchain information"""
        return {
            'length': len(self.chain),
            'difficulty': self.difficulty,
            'pending_transactions': len(self.pending_transactions),
            'latest_block_hash': self.get_latest_block().hash
        }