#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void sortBySort(vector<int>& arr) {
    sort(arr.begin(), arr.end());  // O(N log N): ignores that there are only 3 distinct values
}

int main() {
    vector<vector<int>> tests = {{0, 2, 1, 2, 0, 1}, {}, {1}, {2, 2, 2}, {2, 1, 0}, {0, 0, 1, 1, 2, 2}, {1, 0, 2, 1, 0, 2, 0}};
    for (auto a : tests) {
        string before = show(a);
        sortBySort(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
