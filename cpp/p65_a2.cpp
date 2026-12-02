#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void mergeHalves(vector<int>& arr, int low, int mid, int high) {
    vector<int> temp;
    int left = low, right = mid + 1;
    while (left <= mid && right <= high) temp.push_back(arr[left] <= arr[right] ? arr[left++] : arr[right++]);
    while (left <= mid) temp.push_back(arr[left++]);
    while (right <= high) temp.push_back(arr[right++]);
    for (int i = low; i <= high; i++) arr[i] = temp[i - low];
}

long long countCross(const vector<int>& arr, int low, int mid, int high) {
    int right = mid + 1;  // never moves backwards: the left half is sorted
    long long cnt = 0;
    for (int i = low; i <= mid; i++) {
        while (right <= high && (long long)arr[i] > 2LL * arr[right]) right++;
        cnt += right - (mid + 1);  // right-half values that pair with arr[i]
    }
    return cnt;
}

long long sortCount(vector<int>& arr, int low, int high) {
    if (low >= high) return 0;
    int mid = low + (high - low) / 2;
    long long cnt = sortCount(arr, low, mid) + sortCount(arr, mid + 1, high);
    // count BEFORE merging (the doubled condition needs sorted halves)
    cnt += countCross(arr, low, mid, high);
    mergeHalves(arr, low, mid, high);
    return cnt;
}

long long reversePairs(vector<int> a) { return sortCount(a, 0, (int)a.size() - 1); }

long long reversePairsBrute(const vector<int>& a) {  // reference for the cross-check
    long long cnt = 0;
    for (size_t i = 0; i < a.size(); i++)
        for (size_t j = i + 1; j < a.size(); j++)
            if ((long long)a[i] > 2LL * a[j]) cnt++;
    return cnt;
}

int main() {
    vector<vector<int>> tests = {{4, 1, 2, 3, 1}, {2, 4, 3, 5, 1}, {1, 3, 2, 3, 1}, {}, {5}, {INT_MAX, 1500000000}, {-5, -5}, {3, -1, -4}, {6, 2, 3, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << reversePairs(a) << "\n";
    mt19937 rng(61);
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(rng() % 16);
        for (int& x : a) x = (int)(rng() % 17) - 8;
        if (reversePairs(a) != reversePairsBrute(a)) ok = false;
    }
    cout << "random cross-check (2000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    int n = 100000;  // first half 1e9, second half 1: 50000 * 50000 pairs
    vector<int> big(n);
    for (int i = 0; i < n; i++) big[i] = i < n / 2 ? 1000000000 : 1;
    cout << "100000 elements (50000 x 1e9, then 50000 x 1) -> " << reversePairs(big) << "\n";
    return 0;
}
