#pragma once

#include "Transaction.h"
#include "Blockchain.h"
#include <string>

class Wallet {
private:
    std::string publicKey;
    std::string privateKey;
    
public:
    // Constructor
    Wallet();
    
    // Getters
    std::string getPublicKey() const { return publicKey; }
    std::string getAddress() const { return publicKey; } // In this simple implementation, public key is the address
    
    // Core functionality
    Transaction createTransaction(const std::string& toAddress, double amount);
    void signTransaction(Transaction& transaction);
    double getBalance(const Blockchain& blockchain) const;
    
    // Utility
    std::string toString() const;
    
private:
    void generateKeyPair();
};