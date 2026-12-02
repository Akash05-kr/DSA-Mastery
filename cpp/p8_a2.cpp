#include <bits/stdc++.h>
using namespace std;

void printHello(int n) {
    if (n <= 0) return;  // base case: nothing left to print (<= also guards negatives)
    cout << "Hello\n";           // work done BEFORE the recursive call
    printHello(n - 1);  // smaller problem: N - 1 more times
}

int main() {
    printHello(3);
    cout << "-- N = 0 and N = -2 print nothing --\n";
    printHello(0);
    printHello(-2);
    return 0;
}
