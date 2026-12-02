#include <bits/stdc++.h>
using namespace std;

void solveComb3(int start, int k, int rem, vector<int>& curr, vector<vector<int>>& ans) {
    if ((int)curr.size() == k) {
        if (rem == 0) ans.push_back(curr);
        return;
    }
    for (int i = start; i <= 9; i++) {
        if (i > rem) break; // Sorted pruning: larger i cannot sum to rem
        curr.push_back(i);
        solveComb3(i + 1, k, rem - i, curr, ans);
        curr.pop_back();
    }
}

vector<vector<int>> combinationSum3(int k, int n) {
    vector<vector<int>> ans;
    vector<int> curr;
    solveComb3(1, k, n, curr, ans);
    return ans;
}

int main() {
    auto res = combinationSum3(3, 9);
    for (auto& v : res) {
        for (int x : v) cout << x << " ";
        cout << "\n";
    }
    return 0;
}
