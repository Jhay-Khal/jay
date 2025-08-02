# Blockchain Implementation

A comprehensive blockchain implementation in Python featuring proof-of-work consensus, digital signatures, wallet functionality, and peer-to-peer network simulation.

## 🚀 Features

### Core Blockchain
- **Proof-of-Work Mining**: Adjustable difficulty with SHA-256 hashing
- **Block Creation**: Immutable blocks with transaction validation
- **Chain Validation**: Complete blockchain integrity verification
- **Genesis Block**: Automatic creation of the first block

### Transaction System
- **Digital Signatures**: ECDSA cryptographic signatures for security
- **Transaction Validation**: Automatic verification of signatures and balances
- **Pending Transactions**: Transaction pool for mining
- **Balance Tracking**: Real-time balance calculation for all addresses

### Wallet Management
- **Key Generation**: Automatic ECDSA key pair creation
- **Address Creation**: Base64-encoded public key addresses
- **Transaction Creation**: Sign and create transactions
- **Balance Queries**: Check wallet balance from blockchain
- **Transaction History**: View all transactions for a wallet
- **Import/Export**: Wallet backup and recovery functionality

### Network Simulation
- **Peer-to-Peer Protocol**: Simulated P2P network communication
- **Message Broadcasting**: Flood-based message propagation
- **Blockchain Synchronization**: Automatic chain syncing between nodes
- **Mining Competition**: Multiple nodes competing to mine blocks
- **Network Topology**: Support for various network configurations

## 📁 Project Structure

```
blockchain-implementation/
├── blockchain.py      # Core blockchain classes (Block, Transaction, Blockchain)
├── wallet.py         # Wallet and key management
├── network.py        # P2P network simulation
├── demo.py          # Comprehensive demonstration script
├── requirements.txt # Python dependencies
└── README.md       # This file
```

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd blockchain-implementation
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the demo**:
   ```bash
   python demo.py
   ```

## 📚 Usage Examples

### Basic Blockchain Operations

```python
from blockchain import Blockchain, Transaction
from wallet import Wallet

# Create blockchain
blockchain = Blockchain()

# Create wallets
alice = Wallet("Alice")
bob = Wallet("Bob")
miner = Wallet("Miner")

# Mine initial block to get coins
blockchain.mine_pending_transactions(miner.address)

# Create and add transaction
tx = miner.create_transaction(alice.address, 10.0)
blockchain.add_transaction(tx)

# Mine block with transaction
blockchain.mine_pending_transactions(miner.address)

# Check balances
print(f"Alice balance: {blockchain.get_balance(alice.address)}")
print(f"Miner balance: {blockchain.get_balance(miner.address)}")
```

### Network Simulation

```python
from network import Network

# Create network
network = Network()

# Add nodes
node1 = network.add_node("Node1")
node2 = network.add_node("Node2")
node3 = network.add_node("Node3")

# Connect nodes
network.create_mesh_network()

# Start mining
node1.start_mining(miner_address)

# Broadcast transaction
tx = wallet.create_transaction(recipient_address, amount)
node2.broadcast_transaction(tx)
```

### Wallet Management

```python
from wallet import WalletManager

# Create wallet manager
manager = WalletManager()

# Create new wallet
wallet = manager.create_wallet("MyWallet")

# Export wallet
wallet_data = manager.export_wallet(wallet.address)

# Import wallet
imported_wallet = manager.import_wallet(private_key_hex, "ImportedWallet")
```

## 🔧 Configuration

### Mining Difficulty
Adjust mining difficulty in the `Blockchain` class:

```python
blockchain = Blockchain()
blockchain.difficulty = 5  # Higher = more difficult
```

### Network Settings
Configure network behavior in the `Node` class:

```python
node = Node("NodeID")
node.blockchain.mining_reward = 50  # Adjust mining reward
```

## 🏗️ Architecture

### Class Hierarchy

```
Blockchain
├── Block
│   ├── Transaction[]
│   ├── calculate_hash()
│   └── mine_block()
├── add_transaction()
├── mine_pending_transactions()
└── is_chain_valid()

Wallet
├── private_key (ECDSA)
├── public_key (ECDSA)
├── address (Base64)
├── create_transaction()
└── sign_transaction()

Network
├── Node[]
│   ├── Blockchain
│   ├── peers[]
│   ├── broadcast_message()
│   └── start_mining()
└── create_mesh_network()
```

### Security Features

1. **Cryptographic Hashing**: SHA-256 for block hashes
2. **Digital Signatures**: ECDSA for transaction authentication
3. **Proof-of-Work**: Computational puzzle for consensus
4. **Chain Validation**: Integrity verification at multiple levels
5. **Balance Verification**: Prevents double-spending

## 🧪 Testing

Run the comprehensive demo to test all features:

```bash
python demo.py
```

The demo includes:
- Basic blockchain operations
- Transaction creation and validation
- Wallet functionality
- Network simulation
- Mining competition
- Blockchain analysis

## 📊 Performance

### Mining Performance
- **Difficulty 4**: ~1-10 seconds per block
- **Difficulty 5**: ~10-60 seconds per block
- **Difficulty 6**: ~1-10 minutes per block

### Network Scalability
- Tested with up to 10 nodes
- Message propagation: O(n²) in mesh network
- Blockchain sync: O(chain_length)

## 🔮 Future Enhancements

- [ ] Merkle tree implementation for block verification
- [ ] Smart contract functionality
- [ ] Persistent storage (database integration)
- [ ] REST API for blockchain interaction
- [ ] Web-based wallet interface
- [ ] Consensus algorithms (Proof-of-Stake, etc.)
- [ ] Transaction fees and gas system
- [ ] Multi-signature wallets
- [ ] Blockchain explorer interface

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🎓 Educational Purpose

This implementation is designed for educational purposes to demonstrate:

- **Blockchain Technology**: How blocks are linked and validated
- **Cryptography**: Digital signatures and hashing
- **Distributed Systems**: Peer-to-peer networking concepts
- **Consensus Mechanisms**: Proof-of-work mining
- **Cryptocurrency Concepts**: Wallets, transactions, and balances

## 🙏 Acknowledgments

- Satoshi Nakamoto for the original Bitcoin whitepaper
- The Python cryptography community
- Educational blockchain resources and tutorials

---

**Note**: This is an educational implementation and should not be used in production environments without significant security enhancements and auditing.