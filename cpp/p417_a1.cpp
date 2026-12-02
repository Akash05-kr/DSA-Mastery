#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int matrixChainOrder(const vector<int>& arr, int i, int j) {
        if (i == j) return 0;
        int minCost = INT_MAX;
        for (int k = i; k < j; k++) {
            int total = matrixChainOrder(arr, i, k)
                      + matrixChainOrder(arr, k + 1, j)
                      + arr[i - 1] * arr[k] * arr[j];
            minCost = min(minCost, total);
        }
        return minCost;
    }
};

int main() {
    vector<int> arr = {40, 20, 30, 10, 30};
    Solution sol;
    cout << sol.matrixChainOrder(arr, 1, arr.size() - 1) << "\n";
    return 0;
}
