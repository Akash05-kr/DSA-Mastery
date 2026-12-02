#include <bits/stdc++.h>
using namespace std;

class StockProfit {
public:
    int maxProfit(const vector<int>& Arr, int n) {
        vector<vector<vector<int>>> dp(n + 1, vector<vector<int>>(2, vector<int>(3, 0)));
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int buy = 0; buy <= 1; buy++) {
                for (int cap = 1; cap <= 2; cap++) {
                    if (buy == 0) {
                        dp[ind][buy][cap] = max(dp[ind + 1][0][cap], -Arr[ind] + dp[ind + 1][1][cap]);
                    } else {
                        dp[ind][buy][cap] = max(dp[ind + 1][1][cap], Arr[ind] + dp[ind + 1][0][cap - 1]);
                    }
                }
            }
        }
        return dp[0][0][2];
    }
};

int main() {
    vector<int> prices = {3, 3, 5, 0, 0, 3, 1, 4};
    StockProfit obj;
    cout << obj.maxProfit(prices, prices.size()) << "\n";
    return 0;
}
