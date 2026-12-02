#include <bits/stdc++.h>
using namespace std;

bool checkIthBitBrute(int n, int i) {
    if (n < 0 || i < 0 || i >= 31) return false;
    string bin;
    while (n > 0) { bin.push_back((n % 2) ? '1' : '0'); n /= 2; }
    if (i >= (int)bin.size()) return false;
    return bin[i] == '1';
}

int main() {
    cout << checkIthBitBrute(5, 0) << "\n";
    cout << checkIthBitBrute(5, 1) << "\n";
    cout << checkIthBitBrute(5, 2) << "\n";
    return 0;
}
