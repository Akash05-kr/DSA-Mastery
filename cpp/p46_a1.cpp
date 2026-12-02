#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long maxProfitBrute(const vector<int>& prices) {
    int n = (int)prices.size();
    long long best = 0;  // 0 = do not trade
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            best = max(best, (long long)prices[j] - prices[i]);
    return best;
}

int main() {
    vector<vector<int>> tests = {{7, 1, 5, 3, 6, 4}, {7, 6, 4, 3, 1}, {}, {1}, {1, 2}, {2, 4, 1}, {3, 3, 3}, {5, 1, 6, 2, 8}};
    for (const auto& p : tests) cout << show(p) << " -> " << maxProfitBrute(p) << "\n";
    return 0;
}
