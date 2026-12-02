#include <bits/stdc++.h>
using namespace std;

void print1toN(int n) {
    if (n <= 0) return;  // base case
    print1toN(n - 1);  // first let the smaller numbers print themselves
    cout << n << " ";             // then print n: happens AFTER the call returns
}

int main() {
    print1toN(5);
    cout << "\n";
    return 0;
}
