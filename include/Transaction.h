#pragma once

#include <string>
#include <vector>
#include <memory>

class Transaction {
private:
    std::string transactionId;
    std::string fromAddress;
    std::string toAddress;
    double amount;
    long long timestamp;
    std::string signature;
    
public:
    // Constructors
    Transaction();
    Transaction(const std::string& from, const std::string& to, double amount);
    
    // Getters
    std::string getTransactionId() const { return transactionId; }
    std::string getFromAddress() const { return fromAddress; }
    std::string getToAddress() const { return toAddress; }
    double getAmount() const { return amount; }
    long long getTimestamp() const { return timestamp; }
    std::string getSignature() const { return signature; }
    
    // Core functionality
    std::string calculateHash() const;
    void signTransaction(const std::string& privateKey);
    bool isValid() const;
    
    // Utility
    std::string toString() const;
    
    // Static methods
    static std::string generateTransactionId();
    
private:
    void generateId();
};