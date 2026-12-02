#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int linearSearch(const vector<int>& arr, int target) {
    for (int i = 0; i < (int)arr.size(); i++)
        if (arr[i] == target) return i;  // first match wins
    return -1;  // not found
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{1, 2, 3, 4, 5}, 4}, {{1, 2, 3, 4, 5}, 9}, {{}, 3},
                                            {{7, 7, 7}, 7}, {{5}, 5}, {{4, 2, 9}, 4}};
    for (const auto& [a, t] : tests)
        cout << "search " << t << " in " << show(a) << " -> " << linearSearch(a, t) << "\n";
    return 0;
}
