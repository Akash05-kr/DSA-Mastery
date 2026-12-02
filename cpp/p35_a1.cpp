#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> unionSet(const vector<int>& a, const vector<int>& b) {
    set<int> s;
    for (int x : a) s.insert(x);  // duplicates are ignored automatically
    for (int x : b) s.insert(x);
    return vector<int>(s.begin(), s.end());  // a set iterates in sorted order
}

// same idea with a map (keys are unique and sorted)
vector<int> unionMap(const vector<int>& a, const vector<int>& b) {
    map<int, int> freq;
    for (int x : a) freq[x]++;
    for (int x : b) freq[x]++;
    vector<int> result;
    for (const auto& entry : freq) result.push_back(entry.first);
    return result;
}

int main() {
    vector<pair<vector<int>, vector<int>>> tests = {
        {{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, {2, 3, 4, 4, 5, 11, 12}}, {{}, {}}, {{1, 2}, {}}, {{}, {3, 3}},
        {{1, 1, 2}, {1, 1, 2}}, {{1, 3, 5}, {2, 4, 6}}, {{1, 2, 3}, {7, 8}}};
    for (const auto& [a, b] : tests) {
        vector<int> viaSet = unionSet(a, b), viaMap = unionMap(a, b);
        cout << show(a) << " U " << show(b) << " -> " << show(viaSet) << (viaSet == viaMap ? "" : "  MISMATCH") << "\n";
    }
    return 0;
}
