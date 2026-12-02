#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int searchInsertLinear(const vector<int>& arr, int x) {
    for (int i = 0; i < (int)arr.size(); i++)
        if (arr[i] >= x) return i;  // x is here, or belongs just before this element
    return (int)arr.size();  // x belongs at the end
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{1, 2, 4, 7}, 6}, {{1, 3, 5, 6}, 5}, {{1, 3, 5, 6}, 2}, {{1, 3, 5, 6}, 7}, {{1, 3, 5, 6}, 0}, {{}, 3},
                                            {{4}, 4}, {{4}, 1}};
    for (const auto& [a, x] : tests) cout << show(a) << ", x = " << x << " -> " << searchInsertLinear(a, x) << "\n";
    return 0;
}
