#include <bits/stdc++.h>
using namespace std;

void helperSubseq(const string& s, int idx, string& curr, vector<string>& ans) {
    if (idx == (int)s.size()) {
        if (!curr.empty()) ans.push_back(curr);
        return;
    }
    helperSubseq(s, idx + 1, curr, ans);
    curr.push_back(s[idx]);
    helperSubseq(s, idx + 1, curr, ans);
    curr.pop_back();
}

int main() {
    vector<string> ans; string curr;
    helperSubseq("abc", 0, curr, ans);
    for (const auto& x : ans) cout << x << "\n";
    return 0;
}
