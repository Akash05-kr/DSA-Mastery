#include <bits/stdc++.h>
using namespace std;

vector<int> maxSlidingWindow(const vector<int>& nums, int k) {
    int n = (int)nums.size();
    if (n == 0 || k <= 0 || k > n) return {};
    deque<int> dq; // Decreasing indices: front holds current window max index
    vector<int> res;
    res.reserve(n - k + 1);
    for (int i = 0; i < n; i++) {
        if (!dq.empty() && dq.front() <= i - k) dq.pop_front();
        while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();
        dq.push_back(i);
        if (i >= k - 1) res.push_back(nums[dq.front()]);
    }
    return res;
}

int main() {
    auto r = maxSlidingWindow({4, 0, -1, 3, 5, 3, 6, 8}, 3);
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\n";
    return 0;
}
