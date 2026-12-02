#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int singleBinary(const vector<int>& a) {
    int n = (int)a.size();
    if (n == 1) return a[0];
    // ends are handled first so a[mid - 1], a[mid + 1] always exist
    if (a[0] != a[1]) return a[0];
    if (a[n - 1] != a[n - 2]) return a[n - 1];
    int low = 1, high = n - 2;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        // found: no equal neighbour
        if (a[mid] != a[mid + 1] && a[mid] != a[mid - 1]) return a[mid];
        // even index: pair starts here
        bool aligned = (mid % 2 == 0 && a[mid] == a[mid + 1]) ||
                       // odd index: pair started one earlier
                       (mid % 2 == 1 && a[mid] == a[mid - 1]);
        // pairs are still on even starts: the single one is to the right
        if (aligned) low = mid + 1;
        else high = mid - 1;  // pairing is shifted: the single one is to the left
    }
    return -1;  // impossible for valid input
}

int main() {
    vector<vector<int>> tests = {{1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6}, {1, 1, 3, 5, 5}, {7}, {1, 2, 2}, {1, 1, 2}, {1, 1, 2, 2, 3}, {0, 1, 1, 2, 2},
                                 {1, 1, 2, 3, 3}, {-3, -3, -1, 0, 0}};
    for (const auto& a : tests) cout << show(a) << " -> " << singleBinary(a) << "\n";
    mt19937 rng(23);  // randomised cross-check against XOR on random valid arrays
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        int m = 1 + rng() % 9;  // m distinct values, one of them single
        set<int> s;
        while ((int)s.size() < m) s.insert((int)(rng() % 30) - 10);
        vector<int> vals(s.begin(), s.end()), a;
        int single = rng() % m;
        for (int j = 0; j < m; j++) {
            a.push_back(vals[j]);
            if (j != single) a.push_back(vals[j]);
        }
        int x = 0;
        for (int v : a) x ^= v;
        if (singleBinary(a) != x) ok = false;
    }
    cout << "random cross-check vs XOR (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
