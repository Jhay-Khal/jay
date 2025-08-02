import base64
import time
from ecdsa import SigningKey, VerifyingKey, SECP256k1
from blockchain import Transaction, Blockchain
from typing import List


class Wallet:
    """Cryptocurrency wallet for managing keys and transactions"""
    
    def __init__(self, name: str = None):
        self.name = name or f"Wallet_{int(time.time())}"
        self.private_key = SigningKey.generate(curve=SECP256k1)
        self.public_key = self.private_key.get_verifying_key()
        self.address = self.generate_address()
    
    def generate_address(self) -> str:
        """Generate wallet address from public key"""
        # Use base64 encoded public key as address for simplicity
        public_key_bytes = self.public_key.to_string()
        return base64.b64encode(public_key_bytes).decode()
    
    def get_private_key_hex(self) -> str:
        """Get private key in hexadecimal format"""
        return self.private_key.to_string().hex()
    
    def get_public_key_hex(self) -> str:
        """Get public key in hexadecimal format"""
        return self.public_key.to_string().hex()
    
    def create_transaction(self, recipient_address: str, amount: float) -> Transaction:
        """Create and sign a new transaction"""
        transaction = Transaction(
            sender=self.address,
            recipient=recipient_address,
            amount=amount,
            timestamp=time.time()
        )
        
        # Sign the transaction
        transaction.sign_transaction(self.private_key)
        return transaction
    
    def get_balance(self, blockchain: Blockchain) -> float:
        """Get wallet balance from blockchain"""
        return blockchain.get_balance(self.address)
    
    def get_transaction_history(self, blockchain: Blockchain) -> List[Transaction]:
        """Get all transactions involving this wallet"""
        transactions = []
        
        for block in blockchain.chain:
            for transaction in block.transactions:
                if transaction.sender == self.address or transaction.recipient == self.address:
                    transactions.append(transaction)
        
        return transactions
    
    def __str__(self) -> str:
        """String representation of wallet"""
        return f"Wallet({self.name}): {self.address[:20]}..."
    
    def get_wallet_info(self) -> dict:
        """Get comprehensive wallet information"""
        return {
            'name': self.name,
            'address': self.address,
            'public_key': self.get_public_key_hex(),
            'private_key': self.get_private_key_hex()[:20] + "..."  # Truncated for security
        }


class WalletManager:
    """Manages multiple wallets"""
    
    def __init__(self):
        self.wallets = {}
    
    def create_wallet(self, name: str = None) -> Wallet:
        """Create a new wallet"""
        wallet = Wallet(name)
        self.wallets[wallet.address] = wallet
        return wallet
    
    def get_wallet(self, address: str) -> Wallet:
        """Get wallet by address"""
        return self.wallets.get(address)
    
    def list_wallets(self) -> List[Wallet]:
        """List all wallets"""
        return list(self.wallets.values())
    
    def import_wallet(self, private_key_hex: str, name: str = None) -> Wallet:
        """Import wallet from private key"""
        try:
            private_key_bytes = bytes.fromhex(private_key_hex)
            private_key = SigningKey.from_string(private_key_bytes, curve=SECP256k1)
            
            wallet = Wallet(name)
            wallet.private_key = private_key
            wallet.public_key = private_key.get_verifying_key()
            wallet.address = wallet.generate_address()
            
            self.wallets[wallet.address] = wallet
            return wallet
        except Exception as e:
            raise ValueError(f"Invalid private key: {e}")
    
    def export_wallet(self, address: str) -> dict:
        """Export wallet data"""
        wallet = self.get_wallet(address)
        if not wallet:
            raise ValueError("Wallet not found")
        
        return {
            'name': wallet.name,
            'address': wallet.address,
            'private_key': wallet.get_private_key_hex(),
            'public_key': wallet.get_public_key_hex()
        }