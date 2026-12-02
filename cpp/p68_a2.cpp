#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int lowerBound(const vector<int>& arr, int x) {
    int low = 0, high = (int)arr.size() - 1;
    int ans = (int)arr.size();  // default: x is larger than every element
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] >= x) {
            ans = mid;  // mid is a valid answer ...
            high = mid - 1;  // ... but an earlier one may exist
        } else {
            low = mid + 1;  // arr[mid] < x: the answer is further right
        }
    }
    return ans;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{1, 2, 2, 3}, 2}, {{3, 5, 8, 15, 19}, 9}, {{}, 5}, {{1, 2, 3}, 0}, {{1, 2, 3}, 4},
                                            {{2, 2, 2}, 2}, {{1, 3, 5}, 5}, {{1, 2, 2, 2, 3}, 2}};
    for (const auto& [a, x] : tests) cout << show(a) << ", x = " << x << " -> " << lowerBound(a, x) << "\n";
    mt19937 rng(5);  // randomised cross-check against std::lower_bound (duplicates allowed)
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> a(rng() % 12);
        for (int& v : a) v = (int)(rng() % 10);
        sort(a.begin(), a.end());
        int x = (int)(rng() % 12) - 1;
        if (lowerBound(a, x) != (int)(lower_bound(a.begin(), a.end(), x) - a.begin())) ok = false;
    }
    cout << "random cross-check vs std::lower_bound (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
