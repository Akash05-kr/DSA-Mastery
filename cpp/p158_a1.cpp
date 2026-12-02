#include <bits/stdc++.h>
using namespace std;

bool isBalanced(const string& s) {
    int bal = 0;
    for (char c : s) {
        bal += (c == '(' ? 1 : -1);
        if (bal < 0) return false;
    }
    return bal == 0;
}

void genAllParens(string& curr, int n, vector<string>& res) {
    if ((int)curr.size() == 2 * n) {
        if (isBalanced(curr)) res.push_back(curr);
        return;
    }
    curr.push_back('('); genAllParens(curr, n, res); curr.pop_back();
    curr.push_back(')'); genAllParens(curr, n, res); curr.pop_back();
}

int main() {
    vector<string> res; string curr;
    genAllParens(curr, 3, res);
    for (const auto& s : res) cout << s << "\n";
    return 0;
}
