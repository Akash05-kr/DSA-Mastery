#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long reversePairsBrute(const vector<int>& a) {
    int n = (int)a.size();
    long long cnt = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if ((long long)a[i] > 2LL * a[j]) cnt++;  // 64-bit: 2 * a[j] can overflow int
    return cnt;
}

int main() {
    vector<vector<int>> tests = {{4, 1, 2, 3, 1}, {2, 4, 3, 5, 1}, {1, 3, 2, 3, 1}, {}, {5}, {INT_MAX, 1500000000}, {-5, -5}, {3, -1, -4}, {6, 2, 3, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << reversePairsBrute(a) << "\n";
    return 0;
}
