#include <bits/stdc++.h>
using namespace std;

class StockProfit {
public:
    int maxProfit(const vector<int>& Arr, int n) {
        vector<vector<int>> ahead(2, vector<int>(3, 0)), cur(2, vector<int>(3, 0));
        for (int ind = n - 1; ind >= 0; ind--) {
            for (int buy = 0; buy <= 1; buy++) {
                for (int cap = 1; cap <= 2; cap++) {
                    if (buy == 0) cur[buy][cap] = max(ahead[0][cap], -Arr[ind] + ahead[1][cap]);
                    else cur[buy][cap] = max(ahead[1][cap], Arr[ind] + ahead[0][cap - 1]);
                }
            }
            ahead = cur;
        }
        return ahead[0][2];
    }
};

int main() {
    vector<int> prices = {3, 3, 5, 0, 0, 3, 1, 4};
    StockProfit obj;
    cout << obj.maxProfit(prices, prices.size()) << "\n";
    return 0;
}
