#include <bits/stdc++.h>
using namespace std;

int singleNumberMap(const vector<int>& nums) {
    unordered_map<int, int> freq;
    for (int x : nums) freq[x]++;
    for (auto [val, cnt] : freq) if (cnt == 1) return val;
    return -1;
}

int main() {
    cout << singleNumberMap({1, 2, 2, 4, 3, 1, 4}) << "\n";
    return 0;
}
