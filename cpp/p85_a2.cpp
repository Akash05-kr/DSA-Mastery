#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
// days to ship everything in order with capacity cap
int daysNeeded(const vector<int>& weights, long long cap) {
    int days = 1;
    long long load = 0;
    for (int w : weights) {
        if (load + w > cap) { days++; load = w; }  // the next package does not fit: new day
        else load += w;
    }
    return days;
}

long long shipWithinDays(const vector<int>& weights, int D) { // weights non-empty
    long long low = *max_element(weights.begin(), weights.end());
    // 0LL: a 64-bit sum (int would overflow)
    long long high = accumulate(weights.begin(), weights.end(), 0LL);
    while (low < high) {
        long long mid = low + (high - low) / 2;
        // mid works: the answer is mid or smaller
        if (daysNeeded(weights, mid) <= D) high = mid;
        else low = mid + 1;  // mid is too small
    }
    return low;
}

long long shipLinear(const vector<int>& weights, int D) {  // reference for the cross-check
    long long cap = *max_element(weights.begin(), weights.end());
    while (daysNeeded(weights, cap) > D) cap++;
    return cap;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{5, 4, 5, 2, 3, 4, 5, 6}, 5}, {{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 5}, {{3, 2, 2, 4, 1, 4}, 3}, {{1, 2, 3, 1, 1}, 4},
                                            {{10}, 1}, {{1, 1, 1, 1}, 4}, {{1, 1, 1, 1}, 1}, {{9, 8, 7}, 1}};
    for (const auto& [w, D] : tests) cout << show(w) << ", D = " << D << " -> " << shipWithinDays(w, D) << "\n";
    vector<int> big(50000, 50000);  // total weight 2.5e9 does not fit in int
    cout << "50000 x 50000, D = 1 -> " << shipWithinDays(big, 1) << "\n";
    cout << "50000 x 50000, D = 50000 -> " << shipWithinDays(big, 50000) << "\n";
    mt19937 rng(37);
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> w(1 + rng() % 8);
        for (int& x : w) x = 1 + rng() % 15;
        int D = 1 + rng() % 6;
        if (shipWithinDays(w, D) != shipLinear(w, D)) ok = false;
    }
    cout << "random cross-check vs linear search (3000 cases): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
