#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int frogJump(const vector<int>& height) {
        int n = height.size();
        if (n <= 1) return 0;
        int prev = 0, prev2 = 0;
        for (int i = 1; i < n; i++) {
            int jumpOne = prev + abs(height[i] - height[i - 1]);
            int jumpTwo = (i > 1) ? prev2 + abs(height[i] - height[i - 2]) : INT_MAX;
            int cur = min(jumpOne, jumpTwo);
            prev2 = prev;
            prev = cur;
        }
        return prev;
    }
};

int main() {
    vector<int> h = {30, 10, 60, 10, 60, 50};
    Solution sol;
    cout << sol.frogJump(h) << "\n";
    return 0;
}
