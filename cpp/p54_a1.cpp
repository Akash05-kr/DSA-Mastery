#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long countThreeLoops(const vector<int>& a, long long k) {
    int n = (int)a.size();
    long long cnt = 0;
    for (int i = 0; i < n; i++)
        for (int j = i; j < n; j++) {
            long long sum = 0;
            for (int t = i; t <= j; t++) sum += a[t];
            if (sum == k) cnt++;
        }
    return cnt;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{3, 1, 2, 4}, 6}, {{1, 2, 3}, 3}, {{1, 1, 1}, 2}, {{}, 0}, {{0, 0, 0}, 0},
        {{1, -1, 1, -1}, 0}, {{-1, -1, 1}, 0}, {{5}, 5}, {{1, 2, 3}, 7}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << countThreeLoops(a, k) << "\n";
    return 0;
}
