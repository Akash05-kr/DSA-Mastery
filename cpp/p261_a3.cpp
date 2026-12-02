#include <bits/stdc++.h>
using namespace std;

int jumpMinGreedy(const vector<int>& nums) {
    int n = (int)nums.size();
    if (n <= 1) return 0;
    int jumps = 0, currentEnd = 0, farthest = 0;
    for (int i = 0; i < n - 1; i++) {
        farthest = max(farthest, i + nums[i]);
        if (i == currentEnd) {
            jumps++;
            currentEnd = farthest;
            if (currentEnd >= n - 1) break;
        }
    }
    return jumps;
}

int main() {
    cout << jumpMinGreedy({2, 3, 1, 1, 4}) << "\n";
    cout << jumpMinGreedy({2, 3, 0, 1, 4}) << "\n";
    cout << jumpMinGreedy({5}) << "\n";
    return 0;
}
