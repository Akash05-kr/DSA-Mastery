#include <bits/stdc++.h>
using namespace std;

bool isOddMod(int n) {
    return (n % 2 != 0);
}

int main() {
    cout << isOddMod(7) << "\n";
    cout << isOddMod(10) << "\n";
    return 0;
}
