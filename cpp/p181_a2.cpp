#include <bits/stdc++.h>
using namespace std;

int countSetBitsKernighan(int n) {
    unsigned int u = (unsigned int)n;
    int count = 0;
    while (u > 0) {
        u &= (u - 1); // Clears lowest set bit in O(1)
        count++;
    }
    return count;
}

int main() {
    cout << countSetBitsKernighan(5) << "\n";
    cout << countSetBitsKernighan(15) << "\n";
    return 0;
}
