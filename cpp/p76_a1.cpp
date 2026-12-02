#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int findMinLinear(const vector<int>& nums) {
    int ans = INT_MAX;
    for (int x : nums) ans = min(ans, x);
    return ans;
}

int main() {
    vector<vector<int>> tests = {{4, 5, 6, 7, 0, 1, 2}, {3, 4, 5, 1, 2}, {1, 2, 3, 4, 5}, {2, 1}, {1}, {5, 1, 2, 3, 4}, {2, 3, 4, 5, 1}, {11, 13, 15, 17}};
    for (const auto& a : tests) cout << show(a) << " -> " << findMinLinear(a) << "\n";
    return 0;
}
