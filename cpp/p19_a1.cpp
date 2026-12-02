#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "{";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "}";
}

pair<int, int> highestLowestBrute(const vector<int>& a) {  // a must be non-empty
    int maxFreq = 0, minFreq = INT_MAX, maxEl = 0, minEl = 0;
    for (int x : a) {
        int c = 0;
        for (int y : a) if (y == x) c++;  // recount x from scratch
        if (c > maxFreq || (c == maxFreq && x < maxEl)) { maxFreq = c; maxEl = x; }
        if (c < minFreq || (c == minFreq && x < minEl)) { minFreq = c; minEl = x; }
    }
    return {maxEl, minEl};
}

int main() {
    vector<vector<int>> tests = {{1, 1, 2, 2, 2, 3}, {4, 4, 5, 5}, {5, 3, 3, 5, 7, 7, 9}, {42}, {-1, -1, 2}};
    for (const auto& a : tests) {
        auto [hi, lo] = highestLowestBrute(a);
        cout << show(a) << " -> highest " << hi << ", lowest " << lo << "\n";
    }
    return 0;
}
