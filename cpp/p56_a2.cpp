#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> majorityMap(const vector<int>& v) {
    int n = (int)v.size();
    vector<int> ls;
    map<int, int> counts;
    int mini = n / 3 + 1;  // smallest count that is "more than n/3"
    for (int x : v) {
        counts[x]++;
        // reported exactly once, when the threshold is first reached
        if (counts[x] == mini) ls.push_back(x);
        if (ls.size() == 2) break;
    }
    return ls;
}

int main() {
    vector<vector<int>> tests = {{11, 33, 33, 11, 33, 11}, {1, 2}, {1}, {}, {1, 1, 1, 3, 3, 2, 2, 2}, {1, 2, 3}, {4, 4, 4, 4},
                                 {2, 2, 1, 1, 3, 3}, {3, 3, 4, 2, 4, 4, 2, 4, 4}};
    for (const auto& a : tests) {
        vector<int> r = majorityMap(a);
        sort(r.begin(), r.end());  // the problem does not fix an output order: sort for display
        cout << show(a) << " -> " << show(r) << "\n";
    }
    return 0;
}
