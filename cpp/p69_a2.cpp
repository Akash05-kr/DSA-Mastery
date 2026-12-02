#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int upperBound(const vector<int>& arr, int x) {
    int low = 0, high = (int)arr.size() - 1;
    int ans = (int)arr.size();  // default: nothing is greater than x
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] > x) {
            ans = mid;  // candidate, look for an earlier one
            high = mid - 1;
        } else {
            low = mid + 1;  // arr[mid] <= x: discard mid and everything left of it
        }
    }
    return ans;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{1, 2, 2, 3, 3, 5}, 2}, {{3, 5, 8, 9, 15, 19}, 9}, {{}, 1}, {{1, 1, 1}, 1}, {{5, 6}, 1},
                                            {{1, 2}, 5}, {{1, 2, 2, 2, 3}, 2}};
    for (const auto& [a, x] : tests) cout << show(a) << ", x = " << x << " -> " << upperBound(a, x) << "\n";
    mt19937 rng(5);  // randomised cross-check against std::upper_bound (duplicates allowed)
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> a(rng() % 12);
        for (int& v : a) v = (int)(rng() % 10);
        sort(a.begin(), a.end());
        int x = (int)(rng() % 12) - 1;
        if (upperBound(a, x) != (int)(upper_bound(a.begin(), a.end(), x) - a.begin())) ok = false;
    }
    cout << "random cross-check vs std::upper_bound (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
