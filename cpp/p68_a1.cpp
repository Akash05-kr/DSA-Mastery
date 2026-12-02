#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int lowerBoundLinear(const vector<int>& arr, int x) {
    int n = (int)arr.size();
    for (int i = 0; i < n; i++)
        if (arr[i] >= x) return i;
    return n;  // every element is smaller than x
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{1, 2, 2, 3}, 2}, {{3, 5, 8, 15, 19}, 9}, {{}, 5}, {{1, 2, 3}, 0}, {{1, 2, 3}, 4},
                                            {{2, 2, 2}, 2}, {{1, 3, 5}, 5}, {{1, 2, 2, 2, 3}, 2}};
    for (const auto& [a, x] : tests) cout << show(a) << ", x = " << x << " -> " << lowerBoundLinear(a, x) << "\n";
    return 0;
}
