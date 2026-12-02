#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

bool isSortedBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (arr[j] < arr[i]) return false;  // some later element is smaller
    return true;
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3, 4, 5}, {1, 3, 2}, {}, {7}, {2, 2, 3}, {5, 4, 3}, {1, 2, 3, 5, 4}};
    cout << boolalpha;
    for (const auto& a : tests) cout << show(a) << " -> " << isSortedBrute(a) << "\n";
    return 0;
}
