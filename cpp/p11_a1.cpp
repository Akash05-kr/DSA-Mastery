#include <bits/stdc++.h>
using namespace std;

void printNto1(int n) {
    if (n <= 0) return;  // base case
    cout << n << " ";              // print BEFORE the call: order = order of calls
    printNto1(n - 1);
}

int main() {
    printNto1(5);
    cout << "\n";
    return 0;
}
