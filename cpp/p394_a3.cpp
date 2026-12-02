#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int rodCutting(const vector<int>& price, int n) {
        vector<int> prev(n + 1, 0);
        for (int len = 0; len <= n; len++) prev[len] = price[0] * len;
        for (int ind = 1; ind < n; ind++) {
            int rodLen = ind + 1;
            for (int len = rodLen; len <= n; len++) {
                prev[len] = max(prev[len], price[ind] + prev[len - rodLen]);
            }
        }
        return prev[n];
    }
};

int main() {
    vector<int> price = {1, 5, 8, 9, 10, 17, 17, 20};
    Solution sol;
    cout << sol.rodCutting(price, price.size()) << "\n";
    return 0;
}
