#include <bits/stdc++.h>
using namespace std;

class Solution {
    int solve(int i, int j, const vector<int>& cuts) {
        if (i > j) return 0;
        int mini = INT_MAX;
        for (int ind = i; ind <= j; ind++) {
            int cost = cuts[j + 1] - cuts[i - 1] + solve(i, ind - 1, cuts) + solve(ind + 1, j, cuts);
            mini = min(mini, cost);
        }
        return mini;
    }
public:
    int minimumCost(int n, int c, vector<int> cuts) {
        cuts.push_back(n);
        cuts.insert(cuts.begin(), 0);
        sort(cuts.begin(), cuts.end());
        return solve(1, c, cuts);
    }
};

int main() {
    Solution sol;
    vector<int> cuts = {3, 5, 1, 4};
    cout << sol.minimumCost(7, cuts.size(), cuts) << "\n";
    return 0;
}
