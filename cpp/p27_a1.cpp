#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int largestBySort(vector<int> arr) {  // taken by value: the caller's array is not reordered
    sort(arr.begin(), arr.end());  // O(N log N)
    return arr.back();  // largest element (array must be non-empty)
}

int main() {
    vector<vector<int>> tests = {{2, 5, 1, 3, 0}, {8, 10, 5, 7, 9}, {-7, -3, -9}, {42}, {3, 3, 3}};
    for (const auto& a : tests) cout << show(a) << " -> " << largestBySort(a) << "\n";
    return 0;
}
