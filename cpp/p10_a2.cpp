#include <bits/stdc++.h>
using namespace std;

void print1toNForward(int i, int n) {
    if (i > n) return;  // base case: index passed n
    cout << i << " ";                  // print on the way DOWN
    print1toNForward(i + 1, n);  // go to the next number
}

int main() {
    print1toNForward(1, 5);
    cout << "\n";
    return 0;
}
