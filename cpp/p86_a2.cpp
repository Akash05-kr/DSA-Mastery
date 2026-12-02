#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int kthMissing(const vector<int>& vec, int k) {
    int n = (int)vec.size();
    if (n == 0) return k;  // nothing is present: the k-th missing positive is k
    int missingLast = vec.back() - n;  // missing numbers before the last element
    // the answer lies beyond the array
    if (missingLast < k) return vec.back() + (k - missingLast);
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        int missingBeforeMid = vec[mid] - (mid + 1);  // positives missing before vec[mid]
        if (missingBeforeMid < k) low = mid + 1;  // the k-th missing is still to the right
        else high = mid - 1;
    }
    return k + high + 1;  // high = last index with fewer than k missing before it
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{4, 7, 9, 10}, 5}, {{2, 3, 4, 7, 11}, 5}, {{1, 2, 3, 4}, 2}, {{4, 7, 9, 10}, 1}, {{4, 7, 9, 10}, 4},
                                            {{4, 7, 9, 10}, 7}, {{5, 6, 7, 8}, 3}, {{}, 3}, {{1}, 1}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << kthMissing(a, k) << "\n";
    mt19937 rng(39);  // randomised cross-check against the linear version
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        set<int> s;
        int n = rng() % 10;
        while ((int)s.size() < n) s.insert(1 + rng() % 30);
        vector<int> vec(s.begin(), s.end());
        int k = 1 + rng() % 25;
        int expected = k;
        for (int x : vec) { if (x <= expected) expected++; else break; }
        if (kthMissing(vec, k) != expected) ok = false;
    }
    cout << "random cross-check vs linear version (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
