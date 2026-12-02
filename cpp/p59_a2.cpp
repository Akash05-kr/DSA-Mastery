#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int longestZeroSum(const vector<int>& a) {
    unordered_map<long long, int> first;  // prefix sum -> first index where it occurs
    long long sum = 0;
    int best = 0;
    for (int i = 0; i < (int)a.size(); i++) {
        sum += a[i];
        if (sum == 0) {
            best = i + 1;  // the whole prefix a[0..i] sums to 0
        } else {
            auto it = first.find(sum);
            // a[it->second+1 .. i] sums to 0
            if (it != first.end()) best = max(best, i - it->second);
            else first[sum] = i;  // remember only the FIRST occurrence
        }
    }
    return best;
}

int main() {
    vector<vector<int>> tests = {{9, -3, 3, -1, 6, -5}, {}, {1, 2, 3}, {0}, {0, 0, 0}, {1, -1}, {-1, 1, -1, 1},
                                 {2000000000, 2000000000, 294967296}, {1, 2, -3, 3, -2, 4}, {5, -5, 5}};
    for (const auto& a : tests) cout << show(a) << " -> " << longestZeroSum(a) << "\n";
    return 0;
}
