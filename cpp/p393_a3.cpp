#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int unboundedKnapsack(int n, int W, const vector<int>& val, const vector<int>& wt) {
        vector<int> cur(W + 1, 0);
        for (int cap = wt[0]; cap <= W; cap++) cur[cap] = (cap / wt[0]) * val[0];
        for (int ind = 1; ind < n; ind++) {
            for (int cap = wt[ind]; cap <= W; cap++) {
                cur[cap] = max(cur[cap], val[ind] + cur[cap - wt[ind]]);
            }
        }
        return cur[W];
    }
};

int main() {
    vector<int> wt = {2, 4, 6}, val = {5, 11, 13};
    Solution obj;
    cout << obj.unboundedKnapsack(wt.size(), 10, val, wt) << "\n";
    return 0;
}
