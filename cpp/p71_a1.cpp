#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> floorCeilLinear(const vector<int>& arr, int x) {
    int fl = -1, ce = -1;
    for (int v : arr) {
        if (v <= x) fl = v;  // later elements are larger, so the last one <= x wins
        if (v >= x && ce == -1) ce = v;  // the first one >= x wins
    }
    return {fl, ce};
}

int main() {
    vector<int> base = {3, 4, 4, 7, 8, 10};
    vector<pair<vector<int>, int>> tests = {{base, 5}, {base, 3}, {base, 2}, {base, 11}, {base, 10}, {{}, 4}, {{5}, 5}, {{5}, 6}};
    for (const auto& [a, x] : tests) {
        auto [fl, ce] = floorCeilLinear(a, x);
        cout << show(a) << ", x = " << x << " -> floor " << fl << ", ceil " << ce << "\n";
    }
    return 0;
}
