#include <bits/stdc++.h>
using namespace std;

long long factorialLoop(int n) {
    long long result = 1;  // also covers n = 0 and n = 1
    for (int i = 2; i <= n; i++) result *= i;
    return result;
}

int main() {
    for (int n : {0, 1, 5, 10, 20}) cout << n << "! = " << factorialLoop(n) << "\n";
    return 0;
}
