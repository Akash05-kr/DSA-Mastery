#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long maxProfit(const vector<int>& prices) {
    long long minPrice = LLONG_MAX, best = 0;
    for (int x : prices) {
        minPrice = min(minPrice, (long long)x);  // cheapest buying day so far (today included)
        // sell today: profit is today's price minus that minimum
        best = max(best, (long long)x - minPrice);
    }
    return best;
}

int main() {
    vector<vector<int>> tests = {{7, 1, 5, 3, 6, 4}, {7, 6, 4, 3, 1}, {}, {1}, {1, 2}, {2, 4, 1}, {3, 3, 3}, {5, 1, 6, 2, 8}};
    for (const auto& p : tests) cout << show(p) << " -> " << maxProfit(p) << "\n";
    return 0;
}
