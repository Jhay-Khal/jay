#include "Wallet.h"
#include "Utils.h"
#include <iostream>
#include <sstream>

Wallet::Wallet() {
    generateKeyPair();
}

void Wallet::generateKeyPair() {
    auto keyPair = Utils::generateKeyPair();
    publicKey = keyPair.first;
    privateKey = keyPair.second;
    
    std::cout << "New wallet created!" << std::endl;
    std::cout << "Address: " << publicKey.substr(0, 50) << "..." << std::endl;
}

Transaction Wallet::createTransaction(const std::string& toAddress, double amount) {
    Transaction transaction(publicKey, toAddress, amount);
    signTransaction(transaction);
    return transaction;
}

void Wallet::signTransaction(Transaction& transaction) {
    if (transaction.getFromAddress() != publicKey) {
        std::cerr << "You cannot sign transactions for other wallets!" << std::endl;
        return;
    }
    
    transaction.signTransaction(privateKey);
}

double Wallet::getBalance(const Blockchain& blockchain) const {
    return blockchain.getBalance(publicKey);
}

std::string Wallet::toString() const {
    std::stringstream ss;
    ss << "=== Wallet Info ===" << std::endl;
    ss << "Address (Public Key): " << publicKey.substr(0, 50) << "..." << std::endl;
    ss << "Private Key: " << privateKey.substr(0, 50) << "..." << std::endl;
    return ss.str();
}