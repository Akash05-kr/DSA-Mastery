#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long maxSubarrayTwoLoops(const vector<int>& a) {  // a must be non-empty
    int n = (int)a.size();
    long long best = LLONG_MIN;
    for (int i = 0; i < n; i++) {
        long long sum = 0;
        for (int j = i; j < n; j++) {
            sum += a[j];  // sum of a[i..j]
            best = max(best, sum);
        }
    }
    return best;
}

int main() {
    vector<vector<int>> tests = {{-2, 1, -3, 4, -1, 2, 1, -5, 4}, {-3, -1, -2}, {5}, {-2, -1}, {1, 2, 3},
                                 {2000000000, 2000000000}, {-5, 4, -1, 7, -3}, {0, 0, 0}};
    for (const auto& a : tests) cout << show(a) << " -> " << maxSubarrayTwoLoops(a) << "\n";
    return 0;
}
