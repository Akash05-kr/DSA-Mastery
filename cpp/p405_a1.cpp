#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxProfit(const vector<int>& prices) {
        int maxProfit = 0, n = prices.size();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                maxProfit = max(maxProfit, prices[j] - prices[i]);
            }
        }
        return maxProfit;
    }
};

int main() {
    Solution obj;
    cout << obj.maxProfit({7, 1, 5, 3, 6, 4}) << "\n";
    return 0;
}
