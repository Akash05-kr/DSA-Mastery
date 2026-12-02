#include <bits/stdc++.h>
using namespace std;

int xorTillN(int n) {
    if (n <= 0) return 0;
    int r = n % 4;
    if (r == 0) return n;
    if (r == 1) return 1;
    if (r == 2) return n + 1;
    return 0;
}

int findRangeXOR(int l, int r) {
    return xorTillN(l - 1) ^ xorTillN(r);
}

int main() {
    cout << findRangeXOR(3, 5) << "\n";
    cout << findRangeXOR(1, 3) << "\n";
    cout << findRangeXOR(0, 4) << "\n";
    return 0;
}
