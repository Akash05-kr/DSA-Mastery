#include <bits/stdc++.h>
using namespace std;

class StockBuySell {
public:
    int maximumProfit(const vector<int>& arr, int k) {
        int n = arr.size();
        vector<vector<vector<int>>> dp(n + 1, vector<vector<int>>(2, vector<int>(k + 1, 0)));
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int buy = 0; buy <= 1; buy++) {
                for (int cap = 1; cap <= k; cap++) {
                    if (buy == 0) dp[ind][buy][cap] = max(dp[ind + 1][0][cap], -arr[ind] + dp[ind + 1][1][cap]);
                    else dp[ind][buy][cap] = max(dp[ind + 1][1][cap], arr[ind] + dp[ind + 1][0][cap - 1]);
                }
            }
        }
        return dp[0][0][k];
    }
};

int main() {
    StockBuySell obj;
    cout << obj.maximumProfit({3, 3, 5, 0, 0, 3, 1, 4}, 2) << "\n";
    return 0;
}
