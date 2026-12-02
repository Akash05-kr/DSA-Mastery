#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int stockProfit(const vector<int>& Arr) {
        int n = Arr.size();
        vector<int> cur(2, 0), front1(2, 0), front2(2, 0);
        for (int ind = n - 1; ind >= 0; ind--) {
            cur[0] = max(front1[0], -Arr[ind] + front1[1]);
            cur[1] = max(front1[1], Arr[ind] + front2[0]);
            front2 = front1;
            front1 = cur;
        }
        return front1[0];
    }
};

int main() {
    Solution obj;
    cout << obj.stockProfit({4, 9, 0, 4, 10}) << "\n";
    return 0;
}
