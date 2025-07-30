#include "Block.h"
#include "Utils.h"
#include <sstream>
#include <iostream>
#include <chrono>

Block::Block(int index, const std::vector<Transaction>& transactions, const std::string& previousHash)
    : index(index), transactions(transactions), previousHash(previousHash), nonce(0), difficulty(0) {
    timestamp = Utils::getCurrentTimestamp();
    hash = calculateHash();
}

std::string Block::calculateHash() const {
    std::stringstream ss;
    ss << index << timestamp << getTransactionsHash() << previousHash << nonce;
    return Utils::sha256(ss.str());
}

std::string Block::getTransactionsHash() const {
    std::stringstream ss;
    for (const auto& transaction : transactions) {
        ss << transaction.calculateHash();
    }
    return Utils::sha256(ss.str());
}

void Block::mineBlock(int difficulty) {
    this->difficulty = difficulty;
    std::string target(difficulty, '0');
    
    std::cout << "Mining block " << index << "..." << std::endl;
    auto startTime = std::chrono::high_resolution_clock::now();
    
    while (hash.substr(0, difficulty) != target) {
        nonce++;
        hash = calculateHash();
        
        // Show progress every 100000 iterations
        if (nonce % 100000 == 0) {
            std::cout << "Nonce: " << nonce << ", Hash: " << hash.substr(0, 20) << "..." << std::endl;
        }
    }
    
    auto endTime = std::chrono::high_resolution_clock::now();
    auto duration = std::chrono::duration_cast<std::chrono::milliseconds>(endTime - startTime);
    
    std::cout << "Block mined: " << hash << std::endl;
    std::cout << "Mining took: " << duration.count() << " ms" << std::endl;
    std::cout << "Nonce: " << nonce << std::endl;
}

bool Block::hasValidTransactions() const {
    for (const auto& transaction : transactions) {
        if (!transaction.isValid()) {
            return false;
        }
    }
    return true;
}

std::string Block::toString() const {
    std::stringstream ss;
    ss << "=== Block " << index << " ===\n";
    ss << "Timestamp: " << timestamp << "\n";
    ss << "Previous Hash: " << previousHash << "\n";
    ss << "Hash: " << hash << "\n";
    ss << "Nonce: " << nonce << "\n";
    ss << "Difficulty: " << difficulty << "\n";
    ss << "Transactions (" << transactions.size() << "):\n";
    
    for (size_t i = 0; i < transactions.size(); i++) {
        ss << "  Transaction " << (i + 1) << ":\n";
        std::string txString = transactions[i].toString();
        std::stringstream txStream(txString);
        std::string line;
        while (std::getline(txStream, line)) {
            ss << "    " << line << "\n";
        }
    }
    
    return ss.str();
}