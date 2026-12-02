#include <bits/stdc++.h>
using namespace std;

bool isOddBitwise(int n) {
    return (n & 1) != 0;
}

int main() {
    cout << isOddBitwise(7) << "\n";
    cout << isOddBitwise(10) << "\n";
    cout << isOddBitwise(-3) << "\n";
    return 0;
}
