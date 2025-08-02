#!/usr/bin/env python3
"""
Simple test script to verify blockchain components
"""

import time
from blockchain import Blockchain, Transaction
from wallet import Wallet, WalletManager
from network import Network, Node


def test_basic_blockchain():
    """Test basic blockchain functionality"""
    print("Testing basic blockchain...")
    
    blockchain = Blockchain()
    assert len(blockchain.chain) == 1  # Genesis block
    assert blockchain.is_chain_valid()
    
    # Test mining
    blockchain.mine_pending_transactions("test_address")
    assert len(blockchain.chain) == 2
    assert blockchain.get_balance("test_address") == 10  # Mining reward
    
    print("✓ Basic blockchain tests passed")


def test_wallet():
    """Test wallet functionality"""
    print("Testing wallet functionality...")
    
    wallet1 = Wallet("TestWallet1")
    wallet2 = Wallet("TestWallet2")
    
    assert wallet1.name == "TestWallet1"
    assert len(wallet1.address) > 0
    assert len(wallet1.get_private_key_hex()) > 0
    assert len(wallet1.get_public_key_hex()) > 0
    
    # Test wallet manager
    manager = WalletManager()
    wallet3 = manager.create_wallet("TestWallet3")
    assert wallet3.address in manager.wallets
    
    retrieved_wallet = manager.get_wallet(wallet3.address)
    assert retrieved_wallet == wallet3
    
    print("✓ Wallet tests passed")


def test_transactions():
    """Test transaction functionality"""
    print("Testing transactions...")
    
    blockchain = Blockchain()
    wallet1 = Wallet("Sender")
    wallet2 = Wallet("Recipient")
    
    # Give wallet1 some coins
    blockchain.mine_pending_transactions(wallet1.address)
    assert blockchain.get_balance(wallet1.address) == 10
    
    # Create and add transaction
    tx = wallet1.create_transaction(wallet2.address, 5.0)
    assert tx.is_valid()
    
    blockchain.add_transaction(tx)
    blockchain.mine_pending_transactions(wallet1.address)
    
    assert blockchain.get_balance(wallet1.address) == 15  # 10 - 5 + 10 (mining reward)
    assert blockchain.get_balance(wallet2.address) == 5
    
    print("✓ Transaction tests passed")


def test_network():
    """Test network functionality"""
    print("Testing network...")
    
    network = Network()
    node1 = network.add_node("Node1")
    node2 = network.add_node("Node2")
    
    assert "Node1" in network.nodes
    assert "Node2" in network.nodes
    
    # Connect nodes
    network.connect_nodes("Node1", "Node2")
    assert node2 in node1.peers
    assert node1 in node2.peers
    
    # Test message broadcasting
    node1.broadcast_message("test", {"data": "test_message"})
    time.sleep(0.1)  # Allow message to propagate
    
    # Check if message was received
    assert len(node2.message_history) > 0
    
    print("✓ Network tests passed")


def test_mining():
    """Test mining functionality"""
    print("Testing mining...")
    
    blockchain = Blockchain()
    initial_difficulty = blockchain.difficulty
    
    # Test mining with transactions
    wallet = Wallet("Miner")
    blockchain.mine_pending_transactions(wallet.address)
    
    latest_block = blockchain.get_latest_block()
    assert latest_block.hash.startswith("0" * initial_difficulty)
    assert latest_block.nonce > 0
    
    print("✓ Mining tests passed")


def run_all_tests():
    """Run all test functions"""
    print("🧪 Running Blockchain Tests\n")
    
    try:
        test_basic_blockchain()
        test_wallet()
        test_transactions()
        test_network()
        test_mining()
        
        print("\n✅ All tests passed successfully!")
        print("The blockchain implementation is working correctly.")
        
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        return False
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        return False
    
    return True


if __name__ == "__main__":
    run_all_tests()