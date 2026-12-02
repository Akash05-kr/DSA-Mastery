#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
string showList(const vector<vector<int>>& v) {
    if (v.empty()) return "(none)";
    string s;
    for (size_t i = 0; i < v.size(); i++) s += (i ? " " : "") + show(v[i]);
    return s;
}

// by value: sorting must not touch the caller's array
vector<vector<int>> fourSum(vector<int> nums, int target) {
    int n = (int)nums.size();
    sort(nums.begin(), nums.end());
    vector<vector<int>> ans;
    for (int i = 0; i < n; i++) {
        if (i > 0 && nums[i] == nums[i - 1]) continue;  // avoid duplicate first values
        for (int j = i + 1; j < n; j++) {
            if (j > i + 1 && nums[j] == nums[j - 1]) continue;  // avoid duplicate second values
            int k = j + 1, l = n - 1;
            while (k < l) {
                long long sum = (long long)nums[i] + nums[j] + nums[k] + nums[l];
                if (sum == target) {
                    ans.push_back({nums[i], nums[j], nums[k], nums[l]});
                    k++; l--;
                    while (k < l && nums[k] == nums[k - 1]) k++;  // skip duplicate third values
                    // skip duplicate fourth values
                    while (k < l && nums[l] == nums[l + 1]) l--;
                } else if (sum < target) k++;
                else l--;
            }
        }
    }
    return ans;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{4, 3, 3, 4, 4, 2, 1, 2, 1, 1}, 9}, {{1, 0, -1, 0, -2, 2}, 0}, {{2, 2, 2, 2, 2}, 8}, {{}, 0},
        {{1, 2, 3}, 6}, {{2000000000, 2000000000, -2000000000, -2000000000}, 0}, {{0, 0, 0, 0}, 0},
        {{2000000000, 2000000000, 0, 0}, -294967296}, {{-3, -1, 0, 2, 4, 5}, 2}};
    for (const auto& [a, t] : tests) cout << show(a) << ", target = " << t << " -> " << showList(fourSum(a, t)) << "\n";
    return 0;
}
