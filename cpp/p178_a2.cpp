#include <bits/stdc++.h>
using namespace std;

bool checkIthBit(int n, int i) {
    if (i < 0 || i >= 32) return false;
    return (((unsigned int)n >> i) & 1U) != 0;
}

int main() {
    cout << checkIthBit(5, 0) << "\n";
    cout << checkIthBit(5, 1) << "\n";
    cout << checkIthBit(5, 2) << "\n";
    return 0;
}
