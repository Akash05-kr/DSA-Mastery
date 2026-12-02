#include <bits/stdc++.h>
using namespace std;

void printNameIdx(int i, int n, const string& name) {
    if (i > n) return;  // base case: index passed the limit
    cout << i << ": " << name << "\n";       // work before the recursive call
    printNameIdx(i + 1, n, name);  // move the index forward
}

int main() {
    printNameIdx(1, 4, "Rahul");
    return 0;
}
