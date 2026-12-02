#include <bits/stdc++.h>
using namespace std;

void mergeCountGreater(vector<pair<int, int>>& vec, vector<int>& ans, int low, int mid, int high) {
    vector<pair<int, int>> left(vec.begin() + low, vec.begin() + mid + 1);
    vector<pair<int, int>> right(vec.begin() + mid + 1, vec.begin() + high + 1);
    int i = 0, j = 0, k = low;
    int ls = (int)left.size(), rs = (int)right.size();
    while (i < ls && j < rs) {
        if (left[i].first < right[j].first) {
            ans[left[i].second] += (rs - j); // All right[j..rs-1] exceed left[i] cleanly!
            vec[k++] = left[i++];
        } else {
            vec[k++] = right[j++];
        }
    }
    while (i < ls) vec[k++] = left[i++];
    while (j < rs) vec[k++] = right[j++];
}

void mergeSortCount(vector<pair<int, int>>& vec, vector<int>& ans, int low, int high) {
    if (low >= high) return;
    int mid = low + (high - low) / 2;
    mergeSortCount(vec, ans, low, mid);
    mergeSortCount(vec, ans, mid + 1, high);
    mergeCountGreater(vec, ans, low, mid, high);
}

vector<int> countNGEsQueries(const vector<int>& nums, const vector<int>& queries) {
    int n = (int)nums.size();
    vector<pair<int, int>> vec(n);
    for (int i = 0; i < n; i++) vec[i] = {nums[i], i};
    vector<int> ans(n, 0);
    mergeSortCount(vec, ans, 0, n - 1);
    vector<int> out;
    for (int idx : queries) out.push_back(ans[idx]);
    return out;
}

int main() {
    auto res = countNGEsQueries({3, 4, 2, 7, 5, 8, 10, 6}, {0, 5});
    cout << res[0] << " " << res[1] << "\n";
    return 0;
}
