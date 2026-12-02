#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int majorityBoyerMoore(const vector<int>& v) {
    int cnt = 0, candidate = 0;
    for (int x : v) {
        if (cnt == 0) { candidate = x; cnt = 1; }  // adopt a new candidate
        else if (x == candidate) cnt++;  // a vote for the candidate
        else cnt--;  // a vote against: cancels one vote
    }
    int occurrences = 0;  // verification pass (skip only if a majority is guaranteed)
    for (int x : v) if (x == candidate) occurrences++;
    return occurrences > (int)v.size() / 2 ? candidate : -1;
}

int main() {
    vector<vector<int>> tests = {{2, 2, 1, 1, 1, 2, 2}, {3, 2, 3}, {1}, {}, {1, 2, 3}, {1, 1, 2, 2}, {5, 5, 5, 5}, {-4, -4, 2}, {1, 2, 1, 2, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << majorityBoyerMoore(a) << "\n";
    return 0;
}
