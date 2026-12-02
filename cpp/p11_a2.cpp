#include <bits/stdc++.h>
using namespace std;

void printNto1Back(int i, int n) {
    if (i > n) return;  // base case
    printNto1Back(i + 1, n);  // go deeper first
    cout << i << " ";                  // print while returning: deepest (largest i) first
}

int main() {
    printNto1Back(1, 5);
    cout << "\n";
    return 0;
}
