#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int rotationsOnePass(const vector<int>& a) {
    for (int i = 0; i + 1 < (int)a.size(); i++)
        if (a[i] > a[i + 1]) return i + 1;  // the order breaks here: a[i + 1] is the minimum
    return 0;  // never broke: the array is sorted
}

int main() {
    vector<vector<int>> tests = {{4, 5, 6, 7, 0, 1, 2, 3}, {3, 4, 5, 1, 2}, {1, 2, 3, 4, 5}, {2, 1}, {1}, {}, {5, 1, 2, 3, 4}, {2, 3, 4, 5, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << rotationsOnePass(a) << "\n";
    return 0;
}
