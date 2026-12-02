#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maxProfit(const vector<int>& prices) {
        int minPrice = INT_MAX, maxProfit = 0;
        for (int p : prices) {
            minPrice = min(minPrice, p);
            maxProfit = max(maxProfit, p - minPrice);
        }
        return maxProfit;
    }
};

int main() {
    Solution obj;
    cout << obj.maxProfit({7, 1, 5, 3, 6, 4}) << "\n";
    return 0;
}
