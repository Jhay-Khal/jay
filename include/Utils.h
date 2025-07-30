#pragma once

#include <string>
#include <vector>
#include <openssl/sha.h>
#include <openssl/evp.h>
#include <openssl/pem.h>
#include <openssl/rsa.h>
#include <openssl/rand.h>

class Utils {
public:
    // Hash functions
    static std::string sha256(const std::string& data);
    static std::string sha256(const std::vector<unsigned char>& data);
    
    // String conversion utilities
    static std::string bytesToHex(const std::vector<unsigned char>& bytes);
    static std::vector<unsigned char> hexToBytes(const std::string& hex);
    
    // Time utilities
    static long long getCurrentTimestamp();
    
    // Random number generation
    static std::string generateRandomString(int length);
    
    // Cryptographic utilities
    static std::pair<std::string, std::string> generateKeyPair();
    static std::string signMessage(const std::string& message, const std::string& privateKey);
    static bool verifySignature(const std::string& message, const std::string& signature, const std::string& publicKey);
};