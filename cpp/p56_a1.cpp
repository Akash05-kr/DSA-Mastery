#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> majorityBrute(const vector<int>& v) {
    int n = (int)v.size();
    vector<int> ls;  // answers (at most two)
    for (int i = 0; i < n; i++) {
        if (ls.empty() || ls[0] != v[i]) {  // skip a value that is already an answer
            int cnt = 0;
            for (int j = 0; j < n; j++)
                if (v[j] == v[i]) cnt++;  // count v[i] by linear search
            if (cnt > n / 3) ls.push_back(v[i]);
        }
        if (ls.size() == 2) break;  // at most two elements can qualify
    }
    return ls;
}

int main() {
    vector<vector<int>> tests = {{11, 33, 33, 11, 33, 11}, {1, 2}, {1}, {}, {1, 1, 1, 3, 3, 2, 2, 2}, {1, 2, 3}, {4, 4, 4, 4},
                                 {2, 2, 1, 1, 3, 3}, {3, 3, 4, 2, 4, 4, 2, 4, 4}};
    for (const auto& a : tests) {
        vector<int> r = majorityBrute(a);
        sort(r.begin(), r.end());  // the problem does not fix an output order: sort for display
        cout << show(a) << " -> " << show(r) << "\n";
    }
    return 0;
}
