#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> powerSetBitmask(const vector<int>& nums) {
    int n = (int)nums.size();
    int total = 1 << n;
    vector<vector<int>> ans;
    ans.reserve(total);
    for (int mask = 0; mask < total; mask++) {
        vector<int> subset;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) subset.push_back(nums[i]);
        }
        ans.push_back(move(subset));
    }
    return ans;
}

int main() {
    auto res = powerSetBitmask({5, 7, 8});
    for (const auto& sub : res) {
        cout << "[";
        for (size_t i = 0; i < sub.size(); i++) cout << (i ? "," : "") << sub[i];
        cout << "] ";
    }
    cout << "\n";
    return 0;
}
