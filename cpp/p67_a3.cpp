#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int binarySearchRec(const vector<int>& a, int low, int high, int target) {
    if (low > high) return -1;  // empty range: not found
    int mid = low + (high - low) / 2;
    if (a[mid] == target) return mid;
    if (a[mid] < target) return binarySearchRec(a, mid + 1, high, target);
    return binarySearchRec(a, low, mid - 1, target);
}

int search(const vector<int>& a, int target) {
    return binarySearchRec(a, 0, (int)a.size() - 1, target);
}

int main() {
    vector<int> base = {3, 4, 6, 7, 9, 12, 16, 17};
    vector<pair<vector<int>, int>> tests = {{base, 6}, {base, 17}, {base, 3}, {base, 5}, {base, 100}, {base, -5}, {{}, 4}, {{5}, 5}, {{5}, 4}};
    for (const auto& [a, t] : tests) cout << show(a) << ", target " << t << " -> " << search(a, t) << "\n";
    mt19937 rng(3);  // randomised cross-check against std::binary_search
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        set<int> s;
        int n = rng() % 12;
        while ((int)s.size() < n) s.insert((int)(rng() % 40) - 10);
        vector<int> a(s.begin(), s.end());
        int t = (int)(rng() % 40) - 10;
        int idx = search(a, t);
        bool present = binary_search(a.begin(), a.end(), t);
        if (present != (idx != -1) || (idx != -1 && a[idx] != t)) ok = false;
    }
    cout << "random cross-check vs std::binary_search (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
