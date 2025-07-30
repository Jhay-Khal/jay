#include "Blockchain.h"
#include "Utils.h"
#include <iostream>
#include <sstream>

Blockchain::Blockchain() : difficulty(2), miningReward(100.0) {
    chain.push_back(createGenesisBlock());
}

Block Blockchain::createGenesisBlock() {
    std::vector<Transaction> genesisTransactions;
    // Genesis transaction - mining reward for creating the blockchain
    Transaction genesisTx("", "genesis", 0);
    genesisTransactions.push_back(genesisTx);
    
    Block genesis(0, genesisTransactions, "0");
    genesis.mineBlock(difficulty);
    return genesis;
}

Block Blockchain::getLatestBlock() const {
    return chain.back();
}

void Blockchain::minePendingTransactions(const std::string& miningRewardAddress) {
    // Add mining reward transaction
    Transaction rewardTx("", miningRewardAddress, miningReward);
    pendingTransactions.push_back(rewardTx);
    
    // Create new block
    Block block(chain.size(), pendingTransactions, getLatestBlock().getHash());
    block.mineBlock(difficulty);
    
    std::cout << "Block successfully mined!" << std::endl;
    chain.push_back(block);
    
    // Clear pending transactions
    pendingTransactions.clear();
}

void Blockchain::createTransaction(const Transaction& transaction) {
    // Validate transaction
    if (!transaction.isValid()) {
        std::cout << "Cannot add invalid transaction to chain" << std::endl;
        return;
    }
    
    // Check if sender has sufficient balance (except for genesis transactions)
    if (!transaction.getFromAddress().empty()) {
        double senderBalance = getBalance(transaction.getFromAddress());
        if (senderBalance < transaction.getAmount()) {
            std::cout << "Not enough balance. Transaction rejected." << std::endl;
            std::cout << "Sender balance: " << senderBalance << ", Transaction amount: " << transaction.getAmount() << std::endl;
            return;
        }
    }
    
    pendingTransactions.push_back(transaction);
    std::cout << "Transaction added to pending transactions" << std::endl;
}

double Blockchain::getBalance(const std::string& address) const {
    double balance = 0;
    
    // Go through all blocks and transactions
    for (const auto& block : chain) {
        for (const auto& transaction : block.getTransactions()) {
            // If this address is the sender, subtract the amount
            if (transaction.getFromAddress() == address) {
                balance -= transaction.getAmount();
            }
            
            // If this address is the receiver, add the amount
            if (transaction.getToAddress() == address) {
                balance += transaction.getAmount();
            }
        }
    }
    
    return balance;
}

bool Blockchain::isChainValid() const {
    for (size_t i = 1; i < chain.size(); i++) {
        const Block& currentBlock = chain[i];
        const Block& previousBlock = chain[i - 1];
        
        // Check if current block's hash is valid
        if (currentBlock.getHash() != currentBlock.calculateHash()) {
            std::cout << "Invalid hash at block " << i << std::endl;
            return false;
        }
        
        // Check if current block points to previous block
        if (currentBlock.getPreviousHash() != previousBlock.getHash()) {
            std::cout << "Invalid previous hash at block " << i << std::endl;
            return false;
        }
        
        // Check if all transactions in the block are valid
        if (!currentBlock.hasValidTransactions()) {
            std::cout << "Invalid transactions in block " << i << std::endl;
            return false;
        }
        
        // Check proof of work
        std::string target(currentBlock.getDifficulty(), '0');
        if (currentBlock.getHash().substr(0, currentBlock.getDifficulty()) != target) {
            std::cout << "Invalid proof of work at block " << i << std::endl;
            return false;
        }
    }
    
    return true;
}

void Blockchain::printChain() const {
    for (const auto& block : chain) {
        std::cout << block.toString() << std::endl;
    }
}

std::string Blockchain::getChainInfo() const {
    std::stringstream ss;
    ss << "=== Blockchain Info ===\n";
    ss << "Chain length: " << chain.size() << " blocks\n";
    ss << "Difficulty: " << difficulty << "\n";
    ss << "Mining reward: " << miningReward << "\n";
    ss << "Pending transactions: " << pendingTransactions.size() << "\n";
    ss << "Chain valid: " << (isChainValid() ? "Yes" : "No") << "\n";
    return ss.str();
}