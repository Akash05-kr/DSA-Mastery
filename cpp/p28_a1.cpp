#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> viaSorting(vector<int> a) {  // returns {second smallest, second largest}
    sort(a.begin(), a.end());
    a.erase(unique(a.begin(), a.end()), a.end());  // keep each value once
    if (a.size() < 2) return {-1, -1};  // nothing to return: also avoids a[1] out of bounds
    return {a[1], a[a.size() - 2]};
}

int main() {
    vector<vector<int>> tests = {{1, 2, 4, 6, 7, 5}, {1, 2, 4, 5, 7, 7}, {3, 3}, {5}, {}, {2, 1},
                                 {INT_MAX, 1, INT_MAX}, {-5, -1, -3}};
    for (const auto& a : tests) {
        auto [ss, sl] = viaSorting(a);
        cout << show(a) << " -> second smallest " << ss << ", second largest " << sl << "\n";
    }
    return 0;
}
