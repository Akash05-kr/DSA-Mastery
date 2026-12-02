#include <bits/stdc++.h>
using namespace std;

int setRightmostUnsetBit(int n) {
    if (n == -1) return -1;
    return n | (n + 1);
}

int main() {
    cout << setRightmostUnsetBit(10) << "\n"; // 1010 -> 1011 (11)
    cout << setRightmostUnsetBit(7) << "\n";  // 0111 -> 1111 (15); wait: all lowest bits set!
    return 0;
}
