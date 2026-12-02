#include <bits/stdc++.h>
using namespace std;

void backtrackSub2(int start, const vector<int>& nums, vector<int>& cur, vector<vector<int>>& res) {
    res.push_back(cur);
    for (int i = start; i < (int)nums.size(); i++) {
        if (i > start && nums[i] == nums[i - 1]) continue;
        cur.push_back(nums[i]);
        backtrackSub2(i + 1, nums, cur, res);
        cur.pop_back();
    }
}

vector<vector<int>> subsetsWithDup(vector<int> nums) {
    sort(nums.begin(), nums.end());
    vector<vector<int>> res;
    vector<int> cur;
    backtrackSub2(0, nums, cur, res);
    return res;
}

int main() {
    for (const auto& s : subsetsWithDup({1, 2, 2})) {
        cout << "["; for (size_t i = 0; i < s.size(); i++) cout << (i ? "," : "") << s[i]; cout << "] ";
    }
    cout << "\n";
    return 0;
}
