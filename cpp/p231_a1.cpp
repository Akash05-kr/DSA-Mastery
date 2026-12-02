#include <bits/stdc++.h>
using namespace std;

int niceBrute(const vector<int>& nums, int k) {
    int n = (int)nums.size(), cnt = 0;
    for (int i = 0; i < n; i++) {
        int odd = 0;
        for (int j = i; j < n; j++) {
            if (nums[j] % 2 != 0) odd++;
            if (odd > k) break;
            if (odd == k) cnt++;
        }
    }
    return cnt;
}

int main() {
    cout << niceBrute({1, 1, 2, 1, 1}, 3) << "\n";
    return 0;
}
