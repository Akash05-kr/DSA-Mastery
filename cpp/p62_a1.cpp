#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void mergeExtra(vector<int>& nums1, int m, vector<int>& nums2, int n) {
    vector<int> temp;
    temp.reserve(m + n);
    int i = 0, j = 0;
    while (i < m && j < n) temp.push_back(nums1[i] <= nums2[j] ? nums1[i++] : nums2[j++]);
    while (i < m) temp.push_back(nums1[i++]);
    while (j < n) temp.push_back(nums2[j++]);
    for (int k = 0; k < m + n; k++) nums1[k] = temp[k];  // copy back
}

struct Case { vector<int> nums1; int m; vector<int> nums2; };

int main() {
    vector<Case> tests = {
        {{1, 3, 5, 0, 0, 0}, 3, {2, 4, 6}}, {{1}, 1, {}}, {{0}, 0, {1}}, {{2, 0}, 1, {1}}, {{4, 5, 6, 0, 0, 0}, 3, {1, 2, 3}},
        {{1, 2, 3, 0, 0, 0}, 3, {4, 5, 6}}, {{-1, 0, 0, 3, 3, 3, 0, 0, 0}, 6, {1, 2, 2}}, {{}, 0, {}}};
    for (auto c : tests) {
        string before = show(c.nums1);
        mergeExtra(c.nums1, c.m, c.nums2, (int)c.nums2.size());
        cout << "nums1 = " << before << ", m = " << c.m << ", nums2 = " << show(c.nums2) << " -> " << show(c.nums1) << "\n";
    }
    return 0;
}
