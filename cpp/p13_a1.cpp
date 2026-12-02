#include <bits/stdc++.h>
using namespace std;

long long factorial(int n) {  // valid for 0 <= n <= 20 (21! overflows long long)
    if (n <= 1) return 1;  // base case: 0! = 1! = 1
    return n * factorial(n - 1);  // frame waits, then multiplies by its own n
}

int main() {
    for (int n : {0, 1, 5, 10, 20}) cout << n << "! = " << factorial(n) << "\n";
    return 0;
}
