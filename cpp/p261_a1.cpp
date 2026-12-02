#include <bits/stdc++.h>
using namespace std;

int jumpRec(const vector<int>& nums, int pos) {
    int n = (int)nums.size();
    if (pos >= n - 1) return 0;
    int best = INT_MAX;
    for (int step = 1; step <= nums[pos]; step++) {
        int sub = jumpRec(nums, pos + step);
        if (sub != INT_MAX) best = min(best, 1 + sub);
    }
    return best;
}

int main() {
    cout << jumpRec({2, 3, 1, 1, 4}, 0) << "\n";
    return 0;
}
