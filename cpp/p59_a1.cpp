#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int longestZeroSumBrute(const vector<int>& a) {
    int n = (int)a.size(), best = 0;
    for (int i = 0; i < n; i++) {
        long long sum = 0;  // long long: int sums can wrap around to 0
        for (int j = i; j < n; j++) {
            sum += a[j];
            if (sum == 0) best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    vector<vector<int>> tests = {{9, -3, 3, -1, 6, -5}, {}, {1, 2, 3}, {0}, {0, 0, 0}, {1, -1}, {-1, 1, -1, 1},
                                 {2000000000, 2000000000, 294967296}, {1, 2, -3, 3, -2, 4}, {5, -5, 5}};
    for (const auto& a : tests) cout << show(a) << " -> " << longestZeroSumBrute(a) << "\n";
    return 0;
}
