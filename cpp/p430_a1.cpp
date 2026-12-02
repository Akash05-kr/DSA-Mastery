#include <bits/stdc++.h>
using namespace std;

bool checkBit(int num, int i) {
    return ((static_cast<unsigned int>(num) >> i) & 1U) != 0;
}

int setBit(int num, int i) {
    return static_cast<int>(static_cast<unsigned int>(num) | (1U << i));
}

int main() {
    int num = 9;
    cout << "Bit 3 of 9: " << checkBit(num, 3) << "\n";
    cout << "Bit 2 of 9: " << checkBit(num, 2) << "\n";
    cout << "Set bit 2 of 9: " << setBit(num, 2) << "\n";
    cout << "XOR parity (1^1^0): " << (1 ^ 1 ^ 0) << "\n";
    return 0;
}
