#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> leadersBrute(const vector<int>& a) {
    vector<int> result;
    int n = (int)a.size();
    for (int i = 0; i < n; i++) {
        bool leader = true;
        for (int j = i + 1; j < n; j++)
            // something to the right is bigger OR EQUAL: not strictly greater than all
            if (a[j] >= a[i]) { leader = false; break; }
        if (leader) result.push_back(a[i]);
    }
    return result;
}

int main() {
    vector<vector<int>> tests = {{10, 22, 12, 3, 0, 6}, {16, 17, 4, 3, 5, 2}, {1, 2, 3, 4}, {4, 3, 2, 1}, {5, 5, 5}, {}, {7}};
    for (const auto& a : tests) cout << show(a) << " -> " << show(leadersBrute(a)) << "\n";
    return 0;
}
