#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void nextPermutation(vector<int>& nums) {
    int n = (int)nums.size();
    int index = -1;  // pivot: rightmost position with nums[i] < nums[i+1]
    for (int i = n - 2; i >= 0; i--) {
        if (nums[i] < nums[i + 1]) { index = i; break; }
    }
    if (index == -1) {  // non-increasing: this was the last permutation
        reverse(nums.begin(), nums.end());
        return;
    }
    // suffix is non-increasing: first value > pivot from the right
    for (int i = n - 1; i > index; i--) {
        if (nums[i] > nums[index]) { swap(nums[i], nums[index]); break; }
    }
    // make the suffix the smallest (ascending) tail
    reverse(nums.begin() + index + 1, nums.end());
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3}, {3, 2, 1}, {2, 4, 1, 7, 5, 0}, {1, 1, 5}, {1, 1, 2}, {}, {1}, {1, 3, 2},
                                 {5, 4, 7, 5, 3, 2}, {2, 2, 2}};
    for (auto a : tests) {
        string before = show(a);
        nextPermutation(a);
        cout << before << " -> " << show(a) << "\n";
    }
    mt19937 rng(9);  // randomised cross-check against std::next_permutation (with duplicates)
    bool ok = true;
    for (int t = 0; t < 3000 && ok; t++) {
        vector<int> a(rng() % 8);
        for (int& x : a) x = rng() % 4;
        vector<int> mine = a, lib = a;
        nextPermutation(mine);
        if (!next_permutation(lib.begin(), lib.end())) sort(lib.begin(), lib.end());
        if (mine != lib) ok = false;
    }
    cout << "random cross-check vs std::next_permutation (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
