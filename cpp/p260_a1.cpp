#include <bits/stdc++.h>
using namespace std;

bool canJump(const vector<int>& nums) {
    int n = (int)nums.size(), maxReach = 0;
    for (int i = 0; i < n; i++) {
        if (i > maxReach) return false;
        maxReach = max(maxReach, i + nums[i]);
        if (maxReach >= n - 1) return true;
    }
    return true;
}

int main() {
    cout << (canJump({2, 3, 1, 0, 4}) ? "True" : "False") << "\n";
    cout << (canJump({3, 2, 1, 0, 4}) ? "True" : "False") << "\n";
    return 0;
}
