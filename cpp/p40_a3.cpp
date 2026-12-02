#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int prefixMap(const vector<int>& a, long long k) {
    map<long long, int> firstIndex;  // prefix sum -> FIRST index where it occurs
    long long sum = 0;
    int best = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        sum += a[i];
        if (sum == k) best = max(best, i + 1);  // the whole prefix a[0..i]
        long long rem = sum - k;  // we need an earlier prefix equal to rem
        auto it = firstIndex.find(rem);
        // subarray (it->second, i]
        if (it != firstIndex.end()) best = max(best, i - it->second);
        // keep only the first occurrence (longest subarray)
        if (!firstIndex.count(sum)) firstIndex[sum] = i;
    }
    return best;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{2, 3, 5, 1, 9}, 10}, {{1, 2, 3, 1, 1, 1, 1, 3, 3, 3}, 6}, {{}, 5},
        {{5}, 5}, {{5}, 3}, {{1, 2, 1}, 3}, {{1, 1, 1, 1}, 2}, {{0, 0, 1}, 1}};
    for (const auto& [a, k] : tests)
        cout << show(a) << ", k = " << k << " -> " << prefixMap(a, k) << "\n";
    return 0;
}
