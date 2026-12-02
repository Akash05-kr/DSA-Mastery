#include <bits/stdc++.h>
using namespace std;

void backtrackParens(string& curr, int open, int close, int n, vector<string>& res) {
    if ((int)curr.size() == 2 * n) {
        res.push_back(curr);
        return;
    }
    if (open < n) {
        curr.push_back('(');
        backtrackParens(curr, open + 1, close, n, res);
        curr.pop_back();
    }
    if (close < open) {
        curr.push_back(')');
        backtrackParens(curr, open, close + 1, n, res);
        curr.pop_back();
    }
}

int main() {
    vector<string> res; string curr;
    backtrackParens(curr, 0, 0, 3, res);
    for (const auto& s : res) cout << s << "\n";
    return 0;
}
