cmake_minimum_required(VERSION 3.10)
project(SimpleBlockchain)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find required packages
find_package(OpenSSL REQUIRED)

# Include directories
include_directories(${CMAKE_SOURCE_DIR}/include)

# Source files
set(SOURCES
    src/Transaction.cpp
    src/Block.cpp
    src/Blockchain.cpp
    src/Wallet.cpp
    src/Utils.cpp
)

# Create executable
add_executable(blockchain src/main.cpp ${SOURCES})

# Link libraries
target_link_libraries(blockchain OpenSSL::SSL OpenSSL::Crypto)

# Compiler flags
target_compile_options(blockchain PRIVATE -Wall -Wextra -O2)