# Simple Blockchain Implementation in C++

A comprehensive C++ implementation of a blockchain with proof-of-work consensus, digital signatures, transaction validation, and wallet functionality. This project demonstrates core blockchain concepts including cryptographic hashing, mining, peer-to-peer network simulation, and distributed ledger technology.

## 🚀 Features

### Core Blockchain Features
- **Proof-of-Work Mining**: Adjustable difficulty level with nonce-based mining
- **Digital Signatures**: RSA-based transaction signing and verification
- **Transaction Validation**: Balance checking and signature verification
- **Chain Validation**: Complete blockchain integrity verification
- **Genesis Block**: Automatic creation of the first block

### Wallet Functionality
- **Key Generation**: Automatic RSA key pair generation
- **Transaction Creation**: Secure transaction creation and signing
- **Balance Tracking**: Real-time balance calculation from blockchain
- **Address Management**: Public key as wallet address

### Network Simulation
- **P2P Network**: Simulation of multiple blockchain nodes
- **Transaction Propagation**: Broadcasting transactions across network
- **Consensus**: Proof-of-work based consensus mechanism
- **Mining Rewards**: Incentive system for miners

## 🏗️ Architecture

### Class Structure

```
Utils           - Cryptographic utilities and helper functions
├── SHA-256 hashing
├── RSA key generation
├── Digital signatures
└── String/hex conversions

Transaction     - Individual transaction representation
├── Digital signatures
├── Transaction validation
├── Hash calculation
└── Timestamp tracking

Block           - Block container with proof-of-work
├── Transaction storage
├── Mining algorithm
├── Hash linking
└── Difficulty adjustment

Wallet          - User wallet for key management
├── Key pair generation
├── Transaction creation
├── Transaction signing
└── Balance queries

Blockchain      - Main blockchain logic
├── Chain validation
├── Mining coordination
├── Balance calculation
└── Transaction pool
```

## 📋 Prerequisites

### System Requirements
- **Operating System**: Linux, macOS, or Windows with WSL
- **Compiler**: GCC 7.0+ or Clang 5.0+ with C++17 support
- **Libraries**: OpenSSL development libraries

### Dependencies Installation

#### Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install build-essential libssl-dev cmake
```

#### CentOS/RHEL:
```bash
sudo yum install gcc-c++ openssl-devel cmake
```

#### macOS:
```bash
brew install openssl cmake
```

## 🔧 Building the Project

### Using Makefile (Recommended):
```bash
# Install dependencies (Ubuntu/Debian)
make install-deps

# Build the project
make

# Build and run
make run

# Clean build files
make clean

# Debug build
make debug
```

### Using CMake:
```bash
mkdir build
cd build
cmake ..
make
./blockchain
```

## 🎮 Usage

### Running the Demo
```bash
./blockchain
```

The program will demonstrate:
1. **Blockchain Creation**: Initialize genesis block
2. **Wallet Generation**: Create multiple wallets with key pairs
3. **Mining**: Proof-of-work mining with adjustable difficulty
4. **Transactions**: Create, sign, and validate transactions
5. **Network Simulation**: P2P network behavior
6. **Security Features**: Invalid transaction handling

### Sample Output
```
=== SIMPLE BLOCKCHAIN IMPLEMENTATION ===
Demonstrating proof-of-work, transactions, and wallet functionality

============================================================
  BLOCKCHAIN DEMONSTRATION
============================================================

Creating blockchain...
Mining block 0...
Block mined: 00a1b2c3d4e5f6...
Mining took: 45 ms

Creating wallets...
New wallet created!
Address: -----BEGIN PUBLIC KEY-----MIIBIjANBgkqhkiG9w0BAQEFA...

Alice's balance: 100 coins
Bob's balance: 0 coins
Charlie's balance: 0 coins
```

## 🔬 Technical Details

### Cryptographic Implementation
- **Hashing**: SHA-256 for block and transaction hashing
- **Digital Signatures**: RSA-2048 with SHA-256 for transaction signing
- **Key Generation**: OpenSSL-based RSA key pair generation
- **Proof-of-Work**: Hash-based mining with leading zeros requirement

### Mining Algorithm
```cpp
while (hash.substr(0, difficulty) != target) {
    nonce++;
    hash = calculateHash();
}
```

### Transaction Validation
1. **Signature Verification**: Verify transaction signature against sender's public key
2. **Balance Check**: Ensure sender has sufficient funds
3. **Double Spending Prevention**: Track all transactions in blockchain
4. **Genesis Transactions**: Special handling for mining rewards

### Blockchain Validation
1. **Hash Integrity**: Verify each block's hash
2. **Chain Linking**: Verify previous hash references
3. **Proof-of-Work**: Verify mining difficulty compliance
4. **Transaction Validity**: Validate all transactions in each block

## 🎯 Learning Objectives

This implementation demonstrates:

### Blockchain Technology
- **Immutable Ledger**: Cryptographically linked blocks
- **Decentralization**: No central authority required
- **Consensus Mechanisms**: Proof-of-work implementation
- **Distributed Systems**: P2P network simulation

### Cryptography
- **Hash Functions**: SHA-256 for data integrity
- **Digital Signatures**: RSA for authentication
- **Public Key Cryptography**: Key pair generation and usage
- **Merkle Trees**: Transaction hashing (simplified)

### Distributed Systems
- **Peer-to-Peer Networks**: Node communication simulation
- **Consensus Algorithms**: Agreement on blockchain state
- **Network Protocols**: Transaction propagation
- **Fault Tolerance**: Chain validation and recovery

## 🔧 Customization

### Adjusting Mining Difficulty
```cpp
blockchain.setDifficulty(4); // Requires 4 leading zeros
```

### Changing Mining Reward
```cpp
blockchain.setMiningReward(50.0); // 50 coins per block
```

### Custom Transaction Fees
Extend the `Transaction` class to include fees:
```cpp
class Transaction {
    double fee;
    // ... other members
};
```

## 🐛 Troubleshooting

### Common Issues

**OpenSSL Not Found**:
```bash
# Ubuntu/Debian
sudo apt-get install libssl-dev

# CentOS/RHEL
sudo yum install openssl-devel
```

**Compilation Errors**:
- Ensure C++17 support: `g++ --version`
- Check OpenSSL installation: `pkg-config --libs openssl`

**Runtime Errors**:
- Verify OpenSSL library linking
- Check file permissions for key generation

## 📚 Educational Resources

### Blockchain Concepts
- [Bitcoin Whitepaper](https://bitcoin.org/bitcoin.pdf)
- [Blockchain Basics](https://www.ibm.com/blockchain/what-is-blockchain)
- [Proof of Work Explained](https://en.bitcoin.it/wiki/Proof_of_work)

### Cryptography
- [OpenSSL Documentation](https://www.openssl.org/docs/)
- [Digital Signatures](https://en.wikipedia.org/wiki/Digital_signature)
- [SHA-256 Algorithm](https://en.wikipedia.org/wiki/SHA-2)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Implement your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- OpenSSL for cryptographic functions
- Bitcoin for blockchain inspiration
- C++ community for language support

---

**Note**: This is an educational implementation. For production use, additional security measures, optimization, and testing would be required.