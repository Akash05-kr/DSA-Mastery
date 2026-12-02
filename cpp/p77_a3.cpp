#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int rotationCount(const vector<int>& a) {
    int n = (int)a.size();
    if (n == 0) return 0;  // define the empty array as "not rotated"
    int low = 0, high = n - 1;
    while (low < high) {
        int mid = low + (high - low) / 2;
        if (a[mid] > a[high]) low = mid + 1;  // the minimum is strictly right of mid
        else high = mid;  // a[mid..high] is sorted: minimum at mid or left
    }
    return low;  // index of the minimum = number of rotations
}

int main() {
    vector<vector<int>> tests = {{4, 5, 6, 7, 0, 1, 2, 3}, {3, 4, 5, 1, 2}, {1, 2, 3, 4, 5}, {2, 1}, {1}, {}, {5, 1, 2, 3, 4}, {2, 3, 4, 5, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << rotationCount(a) << "\n";
    mt19937 rng(21);  // randomised cross-check against the index of min_element
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        set<int> s;
        int n = 1 + rng() % 12;
        while ((int)s.size() < n) s.insert((int)(rng() % 40) - 10);
        vector<int> a(s.begin(), s.end());
        rotate(a.begin(), a.begin() + rng() % a.size(), a.end());
        if (rotationCount(a) != (int)(min_element(a.begin(), a.end()) - a.begin())) ok = false;
    }
    cout << "random cross-check vs min_element (3000 rotated arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
