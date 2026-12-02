#include <bits/stdc++.h>
using namespace std;

long long fibIter(int n) {
    if (n <= 1) return n;
    long long a = 0, b = 1;  // F(0), F(1)
    for (int i = 2; i <= n; i++) {
        long long c = a + b;  // F(i)
        a = b;  // slide the window forward
        b = c;
    }
    return b;
}

int main() {
    for (int n : {0, 1, 6, 50, 90}) cout << "fib(" << n << ") = " << fibIter(n) << "\n";
    return 0;
}
