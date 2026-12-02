#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int binarySearch(const vector<int>& a, int target) {
    int low = 0, high = (int)a.size() - 1;
    while (low <= high) {  // the range [low, high] is non-empty
        int mid = low + (high - low) / 2;  // overflow-safe midpoint
        if (a[mid] == target) return mid;
        else if (a[mid] < target) low = mid + 1;  // target can only be to the right
        else high = mid - 1;  // target can only be to the left
    }
    return -1;  // range became empty
}

int main() {
    vector<int> base = {3, 4, 6, 7, 9, 12, 16, 17};
    vector<pair<vector<int>, int>> tests = {{base, 6}, {base, 17}, {base, 3}, {base, 5}, {base, 100}, {base, -5}, {{}, 4}, {{5}, 5}, {{5}, 4}};
    for (const auto& [a, t] : tests) cout << show(a) << ", target " << t << " -> " << binarySearch(a, t) << "\n";
    mt19937 rng(3);  // randomised cross-check against std::binary_search
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        set<int> s;
        int n = rng() % 12;
        while ((int)s.size() < n) s.insert((int)(rng() % 40) - 10);
        vector<int> a(s.begin(), s.end());
        int t = (int)(rng() % 40) - 10;
        int idx = binarySearch(a, t);
        bool present = binary_search(a.begin(), a.end(), t);
        if (present != (idx != -1) || (idx != -1 && a[idx] != t)) ok = false;
    }
    cout << "random cross-check vs std::binary_search (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
