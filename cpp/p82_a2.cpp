#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
long long hoursNeeded(const vector<int>& piles, int k) {
    long long hours = 0;
    // integer ceil(p / k); 64-bit so p + k - 1 cannot overflow
    for (int p : piles) hours += ((long long)p + k - 1) / k;
    return hours;
}

int minEatingSpeed(const vector<int>& piles, long long h) {  // piles non-empty
    if (h < (long long)piles.size()) return -1;
    int lo = 1, hi = *max_element(piles.begin(), piles.end());
    int ans = hi;  // speed max(piles) always finishes in n <= h hours
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        if (hoursNeeded(piles, mid) <= h) {
            ans = mid;  // feasible: try a smaller speed
            hi = mid - 1;
        } else {
            lo = mid + 1;  // too slow: need a larger speed
        }
    }
    return ans;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{7, 15, 6, 3}, 8}, {{25, 12, 8, 14, 19}, 5}, {{3, 6, 7, 11}, 3}, {{3, 6, 7, 11}, 8},
        {{30, 11, 23, 4, 20}, 5}, {{30, 11, 23, 4, 20}, 6}, {{1}, 1}, {{5, 5, 5}, 6}};
    for (const auto& [piles, h] : tests) cout << show(piles) << ", h = " << h << " -> " << minEatingSpeed(piles, h) << "\n";
    cout << "[2000000000], h = 2 -> " << minEatingSpeed(vector<int>{2000000000}, 2) << "\n";   // int arithmetic would overflow here
    mt19937 rng(31);  // randomised cross-check against the linear search
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> piles(1 + rng() % 6);
        for (int& p : piles) p = 1 + rng() % 30;
        long long h = piles.size() + rng() % 20;
        int expected = -1;
        for (int k = 1; k <= 30 && expected == -1; k++) if (hoursNeeded(piles, k) <= h) expected = k;
        if (minEatingSpeed(piles, h) != expected) ok = false;
    }
    cout << "random cross-check vs linear search (3000 cases): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
