#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int lastOccurrence(const vector<int>& v, int key) {
    int start = 0, end = (int)v.size() - 1, res = -1;
    while (start <= end) {
        int mid = start + (end - start) / 2;
        if (v[mid] == key) {
            res = mid;  // remember it ...
            start = mid + 1;  // ... but a later copy may exist on the right
        } else if (key < v[mid]) {
            end = mid - 1;
        } else {
            start = mid + 1;
        }
    }
    return res;
}

int main() {
    vector<int> base = {3, 4, 13, 13, 13, 20, 40};
    vector<pair<vector<int>, int>> tests = {{base, 13}, {base, 60}, {base, 3}, {base, 40}, {{}, 5}, {{5, 5, 5}, 5}, {{1, 2, 3}, 2}, {{1, 2, 2}, 2}};
    for (const auto& [a, k] : tests) cout << show(a) << ", key " << k << " -> " << lastOccurrence(a, k) << "\n";
    mt19937 rng(7);  // randomised cross-check against upper_bound
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> a(rng() % 12);
        for (int& x : a) x = (int)(rng() % 6);
        sort(a.begin(), a.end());
        int k = (int)(rng() % 8) - 1;
        // last index with a[idx] <= k
        int idx = (int)(upper_bound(a.begin(), a.end(), k) - a.begin()) - 1;
        int expected = (idx >= 0 && a[idx] == k) ? idx : -1;
        if (lastOccurrence(a, k) != expected) ok = false;
    }
    cout << "random cross-check vs upper_bound (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
