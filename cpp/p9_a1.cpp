#include <bits/stdc++.h>
using namespace std;

void printName(int n, const string& name) {
    if (n <= 0) return;  // base case
    cout << name << "\n";
    printName(n - 1, name);  // pass the name along by reference (no copies)
}

int main() {
    printName(4, "Rahul");
    return 0;
}
