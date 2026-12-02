#include <bits/stdc++.h>
using namespace std;

void findComb2(int index, int target, const vector<int>& arr, vector<int>& ds, vector<vector<int>>& ans) {
    if (target == 0) {
        ans.push_back(ds);
        return;
    }
    for (int i = index; i < (int)arr.size(); i++) {
        if (i > index && arr[i] == arr[i - 1]) continue;
        if (arr[i] > target) break;
        ds.push_back(arr[i]);
        findComb2(i + 1, target - arr[i], arr, ds, ans);
        ds.pop_back();
    }
}

vector<vector<int>> combinationSum2(vector<int> candidates, int target) {
    sort(candidates.begin(), candidates.end());
    vector<vector<int>> ans;
    vector<int> ds;
    findComb2(0, target, candidates, ds, ans);
    return ans;
}

int main() {
    auto res = combinationSum2({10, 1, 2, 7, 6, 1, 5}, 8);
    for (auto& comb : res) {
        cout << "[";
        for (size_t i = 0; i < comb.size(); i++) cout << (i ? "," : "") << comb[i];
        cout << "]\n";
    }
    return 0;
}
