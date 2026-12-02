#include <bits/stdc++.h>
using namespace std;

void findComb1(int idx, int target, const vector<int>& arr, vector<int>& ds, vector<vector<int>>& ans) {
    if (target == 0) {
        ans.push_back(ds);
        return;
    }
    if (idx == (int)arr.size()) return;
    if (arr[idx] <= target) {
        ds.push_back(arr[idx]);
        findComb1(idx, target - arr[idx], arr, ds, ans); // Stay at idx (unlimited reuse)
        ds.pop_back();
    }
    findComb1(idx + 1, target, arr, ds, ans);
}

vector<vector<int>> combinationSum(const vector<int>& candidates, int target) {
    vector<vector<int>> ans;
    vector<int> ds;
    findComb1(0, target, candidates, ds, ans);
    return ans;
}

int main() {
    auto res = combinationSum({2, 3, 6, 7}, 7);
    for (auto& comb : res) {
        cout << "[";
        for (size_t i = 0; i < comb.size(); i++) cout << (i ? "," : "") << comb[i];
        cout << "]\n";
    }
    return 0;
}
