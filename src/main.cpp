#include "Blockchain.h"
#include "Wallet.h"
#include "Utils.h"
#include <iostream>
#include <vector>
#include <thread>
#include <chrono>

void printSeparator(const std::string& title = "") {
    std::cout << "\n" << std::string(60, '=') << std::endl;
    if (!title.empty()) {
        std::cout << "  " << title << std::endl;
        std::cout << std::string(60, '=') << std::endl;
    }
}

void simulateNetworkDelay() {
    // Simulate network delay
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}

void demonstrateBasicFunctionality() {
    printSeparator("BLOCKCHAIN DEMONSTRATION");
    
    // Create blockchain
    std::cout << "Creating blockchain..." << std::endl;
    Blockchain blockchain;
    
    // Create wallets
    std::cout << "\nCreating wallets..." << std::endl;
    Wallet alice;
    Wallet bob;
    Wallet charlie;
    
    std::cout << "\nInitial blockchain state:" << std::endl;
    std::cout << blockchain.getChainInfo() << std::endl;
    
    printSeparator("MINING INITIAL COINS");
    
    // Mine some initial coins for Alice
    std::cout << "Mining initial coins for Alice..." << std::endl;
    blockchain.minePendingTransactions(alice.getAddress());
    simulateNetworkDelay();
    
    std::cout << "\nAlice's balance: " << alice.getBalance(blockchain) << " coins" << std::endl;
    std::cout << "Bob's balance: " << bob.getBalance(blockchain) << " coins" << std::endl;
    std::cout << "Charlie's balance: " << charlie.getBalance(blockchain) << " coins" << std::endl;
    
    printSeparator("CREATING TRANSACTIONS");
    
    // Alice sends coins to Bob
    std::cout << "Alice sending 30 coins to Bob..." << std::endl;
    Transaction tx1 = alice.createTransaction(bob.getAddress(), 30.0);
    blockchain.createTransaction(tx1);
    simulateNetworkDelay();
    
    // Alice sends coins to Charlie
    std::cout << "Alice sending 20 coins to Charlie..." << std::endl;
    Transaction tx2 = alice.createTransaction(charlie.getAddress(), 20.0);
    blockchain.createTransaction(tx2);
    simulateNetworkDelay();
    
    std::cout << "\nPending transactions: " << blockchain.getPendingTransactions().size() << std::endl;
    
    printSeparator("MINING TRANSACTIONS");
    
    // Mine the pending transactions (Bob becomes the miner)
    std::cout << "Bob mining the pending transactions..." << std::endl;
    blockchain.minePendingTransactions(bob.getAddress());
    simulateNetworkDelay();
    
    std::cout << "\nBalances after mining:" << std::endl;
    std::cout << "Alice's balance: " << alice.getBalance(blockchain) << " coins" << std::endl;
    std::cout << "Bob's balance: " << bob.getBalance(blockchain) << " coins" << std::endl;
    std::cout << "Charlie's balance: " << charlie.getBalance(blockchain) << " coins" << std::endl;
    
    printSeparator("MORE TRANSACTIONS");
    
    // Bob sends coins to Charlie
    std::cout << "Bob sending 50 coins to Charlie..." << std::endl;
    Transaction tx3 = bob.createTransaction(charlie.getAddress(), 50.0);
    blockchain.createTransaction(tx3);
    simulateNetworkDelay();
    
    // Charlie mines this transaction
    std::cout << "Charlie mining the pending transaction..." << std::endl;
    blockchain.minePendingTransactions(charlie.getAddress());
    simulateNetworkDelay();
    
    std::cout << "\nFinal balances:" << std::endl;
    std::cout << "Alice's balance: " << alice.getBalance(blockchain) << " coins" << std::endl;
    std::cout << "Bob's balance: " << bob.getBalance(blockchain) << " coins" << std::endl;
    std::cout << "Charlie's balance: " << charlie.getBalance(blockchain) << " coins" << std::endl;
    
    printSeparator("BLOCKCHAIN VALIDATION");
    
    std::cout << "Validating blockchain..." << std::endl;
    bool isValid = blockchain.isChainValid();
    std::cout << "Blockchain is " << (isValid ? "VALID" : "INVALID") << std::endl;
    
    std::cout << "\nFinal blockchain info:" << std::endl;
    std::cout << blockchain.getChainInfo() << std::endl;
    
    printSeparator("BLOCKCHAIN DETAILS");
    blockchain.printChain();
}

void demonstrateSecurityFeatures() {
    printSeparator("SECURITY DEMONSTRATION");
    
    Blockchain blockchain;
    Wallet alice;
    Wallet bob;
    
    // Mine some coins for Alice
    blockchain.minePendingTransactions(alice.getAddress());
    
    std::cout << "Alice's balance: " << alice.getBalance(blockchain) << " coins" << std::endl;
    
    // Try to create a transaction with insufficient funds
    std::cout << "\nTrying to send more coins than Alice has..." << std::endl;
    Transaction invalidTx = alice.createTransaction(bob.getAddress(), 200.0);
    blockchain.createTransaction(invalidTx);
    
    // Try to create an unsigned transaction
    std::cout << "\nTrying to add an unsigned transaction..." << std::endl;
    Transaction unsignedTx(alice.getAddress(), bob.getAddress(), 10.0);
    blockchain.createTransaction(unsignedTx);
    
    std::cout << "\nPending transactions: " << blockchain.getPendingTransactions().size() << std::endl;
}

void simulatePeerToPeerNetwork() {
    printSeparator("P2P NETWORK SIMULATION");
    
    // Simulate multiple nodes in the network
    std::vector<Blockchain> nodes(3);
    std::vector<Wallet> wallets(3);
    
    std::cout << "Simulating 3 nodes in the network..." << std::endl;
    
    // Each node mines some initial coins
    for (int i = 0; i < 3; i++) {
        std::cout << "\nNode " << (i + 1) << " mining initial coins..." << std::endl;
        nodes[i].minePendingTransactions(wallets[i].getAddress());
        simulateNetworkDelay();
        
        std::cout << "Node " << (i + 1) << " balance: " << wallets[i].getBalance(nodes[i]) << " coins" << std::endl;
    }
    
    // Simulate transaction propagation
    std::cout << "\nSimulating transaction propagation across network..." << std::endl;
    Transaction tx = wallets[0].createTransaction(wallets[1].getAddress(), 25.0);
    
    // Propagate transaction to all nodes
    for (auto& node : nodes) {
        node.createTransaction(tx);
        simulateNetworkDelay();
    }
    
    std::cout << "Transaction propagated to all nodes" << std::endl;
    std::cout << "Pending transactions on each node: ";
    for (const auto& node : nodes) {
        std::cout << node.getPendingTransactions().size() << " ";
    }
    std::cout << std::endl;
    
    // One node mines the transaction
    std::cout << "\nNode 2 mining the transaction..." << std::endl;
    nodes[1].minePendingTransactions(wallets[1].getAddress());
    
    std::cout << "All nodes now have the same chain length: ";
    for (const auto& node : nodes) {
        std::cout << node.getChain().size() << " ";
    }
    std::cout << std::endl;
}

int main() {
    std::cout << "=== SIMPLE BLOCKCHAIN IMPLEMENTATION ===" << std::endl;
    std::cout << "Demonstrating proof-of-work, transactions, and wallet functionality" << std::endl;
    
    try {
        // Basic functionality demonstration
        demonstrateBasicFunctionality();
        
        // Security features demonstration
        demonstrateSecurityFeatures();
        
        // P2P network simulation
        simulatePeerToPeerNetwork();
        
        printSeparator("DEMONSTRATION COMPLETE");
        std::cout << "Blockchain demonstration completed successfully!" << std::endl;
        
    } catch (const std::exception& e) {
        std::cerr << "Error: " << e.what() << std::endl;
        return 1;
    }
    
    return 0;
}