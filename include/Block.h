#pragma once

#include "Transaction.h"
#include <vector>
#include <memory>

class Block {
private:
    int index;
    long long timestamp;
    std::vector<Transaction> transactions;
    std::string previousHash;
    std::string hash;
    int nonce;
    int difficulty;
    
public:
    // Constructors
    Block(int index, const std::vector<Transaction>& transactions, const std::string& previousHash);
    
    // Getters
    int getIndex() const { return index; }
    long long getTimestamp() const { return timestamp; }
    std::vector<Transaction> getTransactions() const { return transactions; }
    std::string getPreviousHash() const { return previousHash; }
    std::string getHash() const { return hash; }
    int getNonce() const { return nonce; }
    int getDifficulty() const { return difficulty; }
    
    // Core functionality
    std::string calculateHash() const;
    void mineBlock(int difficulty);
    bool hasValidTransactions() const;
    
    // Utility
    std::string toString() const;
    
private:
    std::string getTransactionsHash() const;
};