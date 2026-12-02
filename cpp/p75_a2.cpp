#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long iterations = 0;  // counts loop iterations to show the O(N) worst case

bool searchInRotatedII(const vector<int>& arr, int k) {
    int low = 0, high = (int)arr.size() - 1;
    while (low <= high) {
        iterations++;
        int mid = low + (high - low) / 2;
        if (arr[mid] == k) return true;
        // ambiguous: cannot tell which half is sorted
        if (arr[low] == arr[mid] && arr[mid] == arr[high]) {
            low++;  // arr[low] and arr[high] equal arr[mid] != k: safe to drop
            high--;
            continue;
        }
        if (arr[low] <= arr[mid]) {  // left half is sorted
            if (arr[low] <= k && k < arr[mid]) high = mid - 1;
            else low = mid + 1;
        } else {  // right half is sorted
            if (arr[mid] < k && k <= arr[high]) low = mid + 1;
            else high = mid - 1;
        }
    }
    return false;
}

bool searchLinear(const vector<int>& a, int k) { return find(a.begin(), a.end(), k) != a.end(); }

int main() {
    vector<pair<vector<int>, int>> tests = {{{7, 8, 1, 2, 3, 3, 3, 4, 5, 6}, 3}, {{2, 5, 6, 0, 0, 1, 2}, 0}, {{2, 5, 6, 0, 0, 1, 2}, 3}, {{1, 0, 1, 1, 1}, 0},
        {{3, 3, 3, 3, 3}, 3}, {{3, 3, 3, 3, 3}, 5}, {{}, 1}, {{1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1}, 2}, {{1, 1, 1, 1, 2, 1, 1, 1, 1, 1}, 2}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << (searchInRotatedII(a, k) ? "true" : "false") << "\n";
    long long before = iterations;
    iterations = 0;
    vector<int> equalAll(1000000, 3);  // worst case: all equal, k absent
    bool r = searchInRotatedII(equalAll, 5);
    cout << "iterations on 1,000,000 equal elements searching for 5: " << iterations << (r ? " (found?!)" : "") << "\n";
    (void)before;
    mt19937 rng(13);  // randomised cross-check against linear search (many duplicates)
    bool ok = true;
    for (int trial = 0; trial < 5000 && ok; trial++) {
        vector<int> a(rng() % 14);
        for (int& x : a) x = (int)(rng() % 4);
        sort(a.begin(), a.end());
        if (!a.empty()) rotate(a.begin(), a.begin() + rng() % a.size(), a.end());
        int k = (int)(rng() % 6) - 1;
        if (searchInRotatedII(a, k) != searchLinear(a, k)) ok = false;
    }
    cout << "random cross-check vs linear search (5000 rotated arrays with duplicates): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
