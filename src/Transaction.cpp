#include "Transaction.h"
#include "Utils.h"
#include <sstream>
#include <iostream>

Transaction::Transaction() : amount(0), timestamp(Utils::getCurrentTimestamp()) {
    generateId();
}

Transaction::Transaction(const std::string& from, const std::string& to, double amount) 
    : fromAddress(from), toAddress(to), amount(amount), timestamp(Utils::getCurrentTimestamp()) {
    generateId();
}

void Transaction::generateId() {
    transactionId = generateTransactionId();
}

std::string Transaction::generateTransactionId() {
    return Utils::generateRandomString(16);
}

std::string Transaction::calculateHash() const {
    std::stringstream ss;
    ss << transactionId << fromAddress << toAddress << amount << timestamp;
    return Utils::sha256(ss.str());
}

void Transaction::signTransaction(const std::string& privateKey) {
    if (fromAddress.empty()) {
        std::cerr << "Cannot sign transaction without a from address" << std::endl;
        return;
    }
    
    std::string hash = calculateHash();
    signature = Utils::signMessage(hash, privateKey);
}

bool Transaction::isValid() const {
    // Genesis transaction (mining reward) doesn't need signature
    if (fromAddress.empty()) {
        return true;
    }
    
    // Check if transaction is signed
    if (signature.empty()) {
        std::cout << "No signature in this transaction" << std::endl;
        return false;
    }
    
    // Verify signature
    std::string hash = calculateHash();
    return Utils::verifySignature(hash, signature, fromAddress);
}

std::string Transaction::toString() const {
    std::stringstream ss;
    ss << "Transaction ID: " << transactionId << "\n";
    ss << "From: " << (fromAddress.empty() ? "Genesis" : fromAddress.substr(0, 30) + "...") << "\n";
    ss << "To: " << toAddress.substr(0, 30) << "..." << "\n";
    ss << "Amount: " << amount << "\n";
    ss << "Timestamp: " << timestamp << "\n";
    ss << "Signature: " << (signature.empty() ? "None" : signature.substr(0, 20) + "...") << "\n";
    return ss.str();
}