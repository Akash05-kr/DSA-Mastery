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

int minSpeedLinear(const vector<int>& piles, long long h) {  // piles non-empty
    if (h < (long long)piles.size()) return -1;  // each pile needs at least one hour
    int maxPile = *max_element(piles.begin(), piles.end());
    for (int k = 1; k <= maxPile; k++)
        if (hoursNeeded(piles, k) <= h) return k;  // the first speed that works is the minimum
    return maxPile;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{7, 15, 6, 3}, 8}, {{25, 12, 8, 14, 19}, 5}, {{3, 6, 7, 11}, 3}, {{3, 6, 7, 11}, 8},
        {{30, 11, 23, 4, 20}, 5}, {{30, 11, 23, 4, 20}, 6}, {{1}, 1}, {{5, 5, 5}, 6}};
    for (const auto& [piles, h] : tests) cout << show(piles) << ", h = " << h << " -> " << minSpeedLinear(piles, h) << "\n";
    return 0;
}
