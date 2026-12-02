#include <bits/stdc++.h>
using namespace std;

long long sumN(int n) {
    if (n <= 0) return 0;  // base case: empty sum
    return n + sumN(n - 1);  // this frame waits for the smaller sum, then adds n
}

int main() {
    for (int n : {5, 0, 100, 10000}) cout << n << " -> " << sumN(n) << "\n";
    return 0;
}
