#include <bits/stdc++.h>
using namespace std;

int singleNumberXOR(const vector<int>& nums) {
    int x = 0;
    for (int v : nums) x ^= v;
    return x;
}

int main() {
    cout << singleNumberXOR({1, 2, 2, 4, 3, 1, 4}) << "\n";
    cout << singleNumberXOR({5}) << "\n";
    return 0;
}
