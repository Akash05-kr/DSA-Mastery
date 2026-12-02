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

long long shipLinear(const vector<int>& weights, int D) {  // weights non-empty
    long long cap = *max_element(weights.begin(), weights.end());
    while (daysNeeded(weights, cap) > D) cap++;  // the first capacity that works is the minimum
    return cap;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{5, 4, 5, 2, 3, 4, 5, 6}, 5}, {{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 5}, {{3, 2, 2, 4, 1, 4}, 3}, {{1, 2, 3, 1, 1}, 4},
                                            {{10}, 1}, {{1, 1, 1, 1}, 4}, {{1, 1, 1, 1}, 1}, {{9, 8, 7}, 1}};
    for (const auto& [w, D] : tests) cout << show(w) << ", D = " << D << " -> " << shipLinear(w, D) << "\n";
    return 0;
}
