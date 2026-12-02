#include <bits/stdc++.h>
using namespace std;

class StockBuySell {
    int solve(int ind, int buy, int cap, const vector<int>& arr, vector<vector<vector<int>>>& dp) {
        if (ind == (int)arr.size() || cap == 0) return 0;
        if (dp[ind][buy][cap] != -1) return dp[ind][buy][cap];
        if (buy == 0) {
            return dp[ind][buy][cap] = max(solve(ind + 1, 0, cap, arr, dp),
                                           -arr[ind] + solve(ind + 1, 1, cap, arr, dp));
        }
        return dp[ind][buy][cap] = max(solve(ind + 1, 1, cap, arr, dp),
                                       arr[ind] + solve(ind + 1, 0, cap - 1, arr, dp));
    }
public:
    int maximumProfit(const vector<int>& prices, int k) {
        int n = prices.size();
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(2, vector<int>(k + 1, -1)));
        return solve(0, 0, k, prices, dp);
    }
};

int main() {
    StockBuySell obj;
    cout << obj.maximumProfit({3, 3, 5, 0, 0, 3, 1, 4}, 2) << "\n";
    return 0;
}
