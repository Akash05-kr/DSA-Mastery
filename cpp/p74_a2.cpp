#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int searchInRotated(const vector<int>& a, int k) {  // all elements distinct
    int low = 0, high = (int)a.size() - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == k) return mid;
        if (a[low] <= a[mid]) {  // left half [low..mid] is sorted
            // k lies inside the sorted left half
            if (a[low] <= k && k < a[mid]) high = mid - 1;
            else low = mid + 1;
        } else {  // right half [mid..high] is sorted
            // k lies inside the sorted right half
            if (a[mid] < k && k <= a[high]) low = mid + 1;
            else high = mid - 1;
        }
    }
    return -1;
}

int main() {
    vector<int> r = {7, 8, 9, 1, 2, 3, 4, 5, 6};
    vector<pair<vector<int>, int>> tests = {{r, 1}, {r, 7}, {r, 6}, {r, 10}, {{4, 5, 6, 7, 0, 1, 2}, 0}, {{1}, 1}, {{1}, 0}, {{}, 5},
                                            {{3, 1}, 1}, {{5, 1, 3}, 3}, {{1, 2, 3, 4, 5}, 4}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << searchInRotated(a, k) << "\n";
    mt19937 rng(11);  // randomised cross-check against a linear search on rotated arrays
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        set<int> s;
        int n = rng() % 12;
        while ((int)s.size() < n) s.insert((int)(rng() % 30));
        vector<int> a(s.begin(), s.end());
        if (!a.empty()) rotate(a.begin(), a.begin() + rng() % a.size(), a.end());
        int k = (int)(rng() % 32) - 1;
        int expected = -1;
        for (int i = 0; i < (int)a.size(); i++) if (a[i] == k) expected = i;
        if (searchInRotated(a, k) != expected) ok = false;
    }
    cout << "random cross-check vs linear search (3000 rotated arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
