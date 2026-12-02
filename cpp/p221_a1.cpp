#include <bits/stdc++.h>
using namespace std;

vector<int> maxSlidingBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size();
    vector<int> res;
    for (int i = 0; i <= n - k; i++) {
        int mx = nums[i];
        for (int j = i + 1; j < i + k; j++) mx = max(mx, nums[j]);
        res.push_back(mx);
    }
    return res;
}

int main() {
    auto r = maxSlidingBrute({4, 0, -1, 3, 5, 3, 6, 8}, 3);
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\n";
    return 0;
}
