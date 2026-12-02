#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int countLinear(const vector<int>& arr, int x) {
    int cnt = 0;
    for (int v : arr)
        if (v == x) cnt++;
    return cnt;
}

int main() {
    vector<int> base = {2, 2, 3, 3, 3, 3, 4};
    vector<pair<vector<int>, int>> tests = {{base, 3}, {base, 2}, {base, 4}, {base, 5}, {base, 1}, {{}, 5}, {{7, 7, 7}, 7}, {{1, 2, 3}, 2}};
    for (const auto& [a, x] : tests) cout << show(a) << ", x = " << x << " -> " << countLinear(a, x) << "\n";
    return 0;
}
