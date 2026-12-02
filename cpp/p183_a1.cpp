#include <bits/stdc++.h>
using namespace std;

void swapXOR(int& a, int& b) {
    if (&a == &b) return; // Crucial: self-swap with XOR zeroes the variable!
    a = a ^ b;
    b = a ^ b;
    a = a ^ b;
}

int main() {
    int a = 5, b = 10;
    swapXOR(a, b);
    cout << "a = " << a << ", b = " << b << "\n";
    swapXOR(a, a);
    cout << "Self-swap safe: a = " << a << "\n";
    return 0;
}
