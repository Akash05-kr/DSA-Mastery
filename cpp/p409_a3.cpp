#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int maximumProfit(int n, int fee, const vector<int>& Arr) {
        vector<long long> ahead(2, 0), cur(2, 0);
        for (int ind = n - 1; ind >= 0; ind--) {
            cur[0] = max(ahead[0], -static_cast<long long>(Arr[ind]) + ahead[1]);
            cur[1] = max(ahead[1], static_cast<long long>(Arr[ind]) - fee + ahead[0]);
            ahead.swap(cur);
        }
        return static_cast<int>(ahead[0]);
    }
};

int main() {
    Solution obj;
    vector<int> prices = {1, 3, 2, 8, 4, 9};
    cout << obj.maximumProfit(prices.size(), 2, prices) << "\n";
    return 0;
}
