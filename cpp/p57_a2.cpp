#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
string showList(const vector<vector<int>>& v) {
    if (v.empty()) return "(none)";
    string s;
    for (size_t i = 0; i < v.size(); i++) s += (i ? " " : "") + show(v[i]);
    return s;
}

vector<vector<int>> threeSumHash(const vector<int>& arr) {
    int n = (int)arr.size();
    set<vector<int>> st;
    for (int i = 0; i < n; i++) {
        set<long long> seen;  // values arr[i+1 .. j-1]
        for (int j = i + 1; j < n; j++) {
            // the only value that completes the triplet
            long long third = -((long long)arr[i] + arr[j]);
            if (seen.count(third)) {
                // third came from the array, so it fits in int
                vector<int> t = {arr[i], arr[j], (int)third};
                sort(t.begin(), t.end());
                st.insert(t);
            }
            seen.insert(arr[j]);  // insert AFTER the lookup
        }
    }
    return vector<vector<int>>(st.begin(), st.end());
}

int main() {
    vector<vector<int>> tests = {{-1, 0, 1, 2, -1, -4}, {0, 0, 0}, {0, 0, 0, 0}, {1, 2, 3}, {}, {-2, 0, 0, 2, 2},
        {-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6}, {INT_MAX, INT_MAX, 2}, {-1, -1, -1, 2, 2}, {3, 0, -2, -1, 1, 2}};
    for (const auto& a : tests) cout << show(a) << " -> " << showList(threeSumHash(a)) << "\n";
    return 0;
}
