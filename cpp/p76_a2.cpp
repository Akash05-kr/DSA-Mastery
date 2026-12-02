#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int findMin(const vector<int>& nums) {  // non-empty, distinct elements
    int low = 0, high = (int)nums.size() - 1;
    while (low < high) {  // stop when one candidate remains
        int mid = low + (high - low) / 2;
        if (nums[mid] > nums[high]) {
            low = mid + 1;  // mid is in the left sorted part: minimum is to the right
        } else {
            high = mid;  // [mid..high] is sorted: minimum is at mid or to its left
        }
    }
    return nums[low];  // low == high
}

int main() {
    vector<vector<int>> tests = {{4, 5, 6, 7, 0, 1, 2}, {3, 4, 5, 1, 2}, {1, 2, 3, 4, 5}, {2, 1}, {1}, {5, 1, 2, 3, 4}, {2, 3, 4, 5, 1}, {11, 13, 15, 17}};
    for (const auto& a : tests) cout << show(a) << " -> " << findMin(a) << "\n";
    cout << "duplicates break it (known limitation): [3, 3, 1, 3] -> " << findMin(vector<int>{3, 3, 1, 3}) << " (true minimum 1)\n";
    mt19937 rng(15);  // randomised cross-check against std::min_element on rotated arrays
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        set<int> s;
        int n = 1 + rng() % 12;
        while ((int)s.size() < n) s.insert((int)(rng() % 40) - 10);
        vector<int> a(s.begin(), s.end());
        rotate(a.begin(), a.begin() + rng() % a.size(), a.end());
        if (findMin(a) != *min_element(a.begin(), a.end())) ok = false;
    }
    cout << "random cross-check vs min_element (3000 rotated arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
