#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void mergeBack(vector<int>& nums1, int m, vector<int>& nums2, int n) {
    int i = m - 1;  // last real element of nums1
    int j = n - 1;  // last element of nums2
    int k = m + n - 1;  // last slot of nums1 (including the spare slots)
    while (i >= 0 && j >= 0) {
        if (nums1[i] > nums2[j]) nums1[k--] = nums1[i--];  // the larger one goes to the back
        else                     nums1[k--] = nums2[j--];
    }
    // leftovers of nums2; leftovers of nums1 are already in place
    while (j >= 0) nums1[k--] = nums2[j--];
}

struct Case { vector<int> nums1; int m; vector<int> nums2; };

int main() {
    vector<Case> tests = {
        {{1, 3, 5, 0, 0, 0}, 3, {2, 4, 6}}, {{1}, 1, {}}, {{0}, 0, {1}}, {{2, 0}, 1, {1}}, {{4, 5, 6, 0, 0, 0}, 3, {1, 2, 3}},
        {{1, 2, 3, 0, 0, 0}, 3, {4, 5, 6}}, {{-1, 0, 0, 3, 3, 3, 0, 0, 0}, 6, {1, 2, 2}}, {{}, 0, {}}};
    for (auto c : tests) {
        string before = show(c.nums1);
        mergeBack(c.nums1, c.m, c.nums2, (int)c.nums2.size());
        cout << "nums1 = " << before << ", m = " << c.m << ", nums2 = " << show(c.nums2) << " -> " << show(c.nums1) << "\n";
    }
    return 0;
}
