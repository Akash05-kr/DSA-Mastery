#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int findMaxConsecutiveOnes(const vector<int>& nums) {
    int cnt = 0, maxi = 0;
    for (int x : nums) {
        if (x == 1) cnt++;  // the current run grows
        else        cnt = 0;  // a 0 breaks the run
        maxi = max(maxi, cnt);  // update after every element so a final run is not missed
    }
    return maxi;
}

int main() {
    vector<vector<int>> tests = {{1, 1, 0, 1, 1, 1}, {}, {0, 0}, {1, 1, 1}, {1, 0, 1}, {0, 1, 1, 0, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << findMaxConsecutiveOnes(a) << "\n";
    return 0;
}
