#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "{";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "}";
}

pair<int, int> highestLowest(const vector<int>& a) {  // a must be non-empty
    unordered_map<int, int> freq;
    for (int x : a) freq[x]++;  // O(N) counting pass

    int maxFreq = INT_MIN, minFreq = INT_MAX;
    int maxEl = -1, minEl = -1;
    for (const auto& [value, f] : freq) {  // C++17 structured bindings
        if (f > maxFreq || (f == maxFreq && value < maxEl)) { maxFreq = f; maxEl = value; }
        if (f < minFreq || (f == minFreq && value < minEl)) { minFreq = f; minEl = value; }
    }
    return {maxEl, minEl};
}

int main() {
    vector<vector<int>> tests = {{1, 1, 2, 2, 2, 3}, {4, 4, 5, 5}, {5, 3, 3, 5, 7, 7, 9}, {42}, {-1, -1, 2}};
    for (const auto& a : tests) {
        auto [hi, lo] = highestLowest(a);
        cout << show(a) << " -> highest " << hi << ", lowest " << lo << "\n";
    }
    return 0;
}
