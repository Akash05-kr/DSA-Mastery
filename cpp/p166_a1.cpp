#include <bits/stdc++.h>
using namespace std;

void findSubSet(int idx, const vector<int>& nums, vector<int>& ds, set<vector<int>>& st) {
    if (idx == (int)nums.size()) {
        st.insert(ds);
        return;
    }
    ds.push_back(nums[idx]);
    findSubSet(idx + 1, nums, ds, st);
    ds.pop_back();
    findSubSet(idx + 1, nums, ds, st);
}

vector<vector<int>> subsetsWithDupBrute(vector<int> nums) {
    sort(nums.begin(), nums.end());
    set<vector<int>> st;
    vector<int> ds;
    findSubSet(0, nums, ds, st);
    return vector<vector<int>>(st.begin(), st.end());
}

int main() {
    for (const auto& s : subsetsWithDupBrute({1, 2, 2})) {
        cout << "["; for (size_t i = 0; i < s.size(); i++) cout << (i ? "," : "") << s[i]; cout << "] ";
    }
    cout << "\n";
    return 0;
}
