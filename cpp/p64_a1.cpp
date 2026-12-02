#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long inversionsBrute(const vector<int>& a) {
    int n = (int)a.size();
    long long cnt = 0;  // long long: up to N(N-1)/2 pairs
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (a[i] > a[j]) cnt++;
    return cnt;
}

int main() {
    vector<vector<int>> tests = {{5, 4, 3, 2, 1}, {1, 2, 3}, {}, {2, 4, 1, 3, 5}, {1, 1, 1}, {3, -1, 2, -5}, {7}, {2, 1, 2, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << inversionsBrute(a) << "\n";
    return 0;
}
