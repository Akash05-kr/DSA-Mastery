#include <bits/stdc++.h>
using namespace std;

bool isPowerOfTwo(int n) {
    return n > 0 && (n & (n - 1)) == 0;
}

int main() {
    cout << isPowerOfTwo(16) << "\n";
    cout << isPowerOfTwo(3) << "\n";
    cout << isPowerOfTwo(0) << "\n";
    cout << isPowerOfTwo(INT_MIN) << "\n";
    return 0;
}
