#pragma once

#include "Block.h"
#include "Transaction.h"
#include <vector>
#include <unordered_map>

class Blockchain {
private:
    std::vector<Block> chain;
    int difficulty;
    std::vector<Transaction> pendingTransactions;
    double miningReward;
    
public:
    // Constructor
    Blockchain();
    
    // Getters
    std::vector<Block> getChain() const { return chain; }
    int getDifficulty() const { return difficulty; }
    double getMiningReward() const { return miningReward; }
    std::vector<Transaction> getPendingTransactions() const { return pendingTransactions; }
    
    // Setters
    void setDifficulty(int difficulty) { this->difficulty = difficulty; }
    void setMiningReward(double reward) { this->miningReward = reward; }
    
    // Core functionality
    Block getLatestBlock() const;
    void minePendingTransactions(const std::string& miningRewardAddress);
    void createTransaction(const Transaction& transaction);
    double getBalance(const std::string& address) const;
    bool isChainValid() const;
    
    // Utility
    void printChain() const;
    std::string getChainInfo() const;
    
private:
    Block createGenesisBlock();
};