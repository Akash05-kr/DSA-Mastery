#include <bits/stdc++.h>
using namespace std;

vector<string> getSubseqBitmask(const string& s) {
    int n = (int)s.size();
    int total = 1 << n;
    vector<string> ans;
    for (int mask = 1; mask < total; mask++) {
        string curr;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) curr.push_back(s[i]);
        }
        ans.push_back(curr);
    }
    return ans;
}

int main() {
    for (const auto& x : getSubseqBitmask("abc")) cout << x << "\n";
    return 0;
}
