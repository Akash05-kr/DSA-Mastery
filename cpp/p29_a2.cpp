#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

bool isSorted(const vector<int>& arr) {
    for (size_t i = 1; i < arr.size(); i++)
        if (arr[i] < arr[i - 1]) return false;  // a descent: not sorted
    return true;  // also true for 0 or 1 element
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3, 4, 5}, {1, 3, 2}, {}, {7}, {2, 2, 3}, {5, 4, 3}, {1, 2, 3, 5, 4}};
    cout << boolalpha;
    for (const auto& a : tests) cout << show(a) << " -> " << isSorted(a) << "\n";
    return 0;
}
