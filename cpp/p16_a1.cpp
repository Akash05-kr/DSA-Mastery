#include <bits/stdc++.h>
using namespace std;

long long calls = 0;  // counts calls to show the exponential blow-up

long long fibNaive(int n) {
    calls++;
    if (n <= 1) return n;  // base cases: F(0) = 0, F(1) = 1
    return fibNaive(n - 1) + fibNaive(n - 2);
}

int main() {
    for (int n : {0, 1, 2, 6, 10, 20, 30}) {
        calls = 0;
        long long value = fibNaive(n);
        cout << "fib(" << n << ") = " << value << "  calls = " << calls << "\n";
    }
    return 0;
}
