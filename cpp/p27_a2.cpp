#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int largestScan(const vector<int>& arr) {  // arr must be non-empty
    int best = arr[0];  // start from a real element, never from 0
    for (size_t i = 1; i < arr.size(); i++)
        if (arr[i] > best) best = arr[i];  // found something bigger
    return best;
}

int main() {
    vector<vector<int>> tests = {{2, 5, 1, 3, 0}, {8, 10, 5, 7, 9}, {-7, -3, -9}, {42}, {3, 3, 3}};
    for (const auto& a : tests) cout << show(a) << " -> " << largestScan(a) << "\n";
    return 0;
}
