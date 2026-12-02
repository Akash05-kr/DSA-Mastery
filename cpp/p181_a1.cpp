#include <bits/stdc++.h>
using namespace std;

int countSetBitsShift(int n) {
    unsigned int u = (unsigned int)n;
    int count = 0;
    while (u > 0) {
        count += (int)(u & 1U);
        u >>= 1;
    }
    return count;
}

int main() {
    cout << countSetBitsShift(5) << "\n";
    cout << countSetBitsShift(15) << "\n";
    return 0;
}
