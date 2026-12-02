#include <bits/stdc++.h>
using namespace std;

class StockProfit {
    int getAns(const vector<int>& Arr, int n, int ind, int buy, int cap, vector<vector<vector<int>>>& dp) {
        if (ind == n || cap == 0) return 0;
        if (dp[ind][buy][cap] != -1) return dp[ind][buy][cap];
        int profit;
        if (buy == 0) {
            profit = max(getAns(Arr, n, ind + 1, 0, cap, dp),
                         -Arr[ind] + getAns(Arr, n, ind + 1, 1, cap, dp));
        } else {
            profit = max(getAns(Arr, n, ind + 1, 1, cap, dp),
                         Arr[ind] + getAns(Arr, n, ind + 1, 0, cap - 1, dp));
        }
        return dp[ind][buy][cap] = profit;
    }
public:
    int maxProfit(const vector<int>& prices, int n) {
        vector<vector<vector<int>>> dp(n, vector<vector<int>>(2, vector<int>(3, -1)));
        return getAns(prices, n, 0, 0, 2, dp);
    }
};

int main() {
    vector<int> prices = {3, 3, 5, 0, 0, 3, 1, 4};
    StockProfit obj;
    cout << obj.maxProfit(prices, prices.size()) << "\n";
    return 0;
}
