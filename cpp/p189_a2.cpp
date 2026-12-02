#include <bits/stdc++.h>
using namespace std;

vector<int> twoSingleXOR(const vector<int>& nums) {
    unsigned int x = 0;
    for (int v : nums) x ^= (unsigned int)v;
    unsigned int rightmostBit = x & (~x + 1U); // Safe LSB isolation across all 32 bits
    int a = 0, b = 0;
    for (int v : nums) {
        if ((unsigned int)v & rightmostBit) a ^= v;
        else b ^= v;
    }
    return (a < b) ? vector<int>{a, b} : vector<int>{b, a};
}

int main() {
    auto res = twoSingleXOR({1, 2, 1, 3, 5, 2});
    cout << res[0] << " " << res[1] << "\n";
    auto res2 = twoSingleXOR({INT_MIN, 0, 5, 5});
    cout << res2[0] << " " << res2[1] << "\n";
    return 0;
}
