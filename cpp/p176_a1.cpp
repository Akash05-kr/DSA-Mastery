#include <bits/stdc++.h>
using namespace std;

void dfsExpr(const string& num, long long target, int start,
             long long curVal, long long lastOp,
             const string& expr, vector<string>& res) {
    if (start == (int)num.size()) {
        if (curVal == target) res.push_back(expr);
        return;
    }
    for (int i = start; i < (int)num.size(); i++) {
        if (i > start && num[start] == '0') break; // Disallow multi-digit leading zeros
        string part = num.substr(start, i - start + 1);
        long long val = stoll(part);
        if (start == 0) {
            dfsExpr(num, target, i + 1, val, val, part, res);
        } else {
            dfsExpr(num, target, i + 1, curVal + val, val, expr + "+" + part, res);
            dfsExpr(num, target, i + 1, curVal - val, -val, expr + "-" + part, res);
            dfsExpr(num, target, i + 1, curVal - lastOp + lastOp * val, lastOp * val, expr + "*" + part, res);
        }
    }
}

vector<string> addOperators(const string& num, int target) {
    vector<string> res;
    if (num.empty()) return res;
    dfsExpr(num, target, 0, 0, 0, "", res);
    return res;
}

int main() {
    auto p1 = addOperators("123", 6);
    for (size_t i = 0; i < p1.size(); i++) cout << (i ? " " : "") << p1[i];
    cout << "\n";
    auto p2 = addOperators("232", 8);
    for (size_t i = 0; i < p2.size(); i++) cout << (i ? " " : "") << p2[i];
    cout << "\n";
    auto p3 = addOperators("105", 5);
    for (size_t i = 0; i < p3.size(); i++) cout << (i ? " " : "") << p3[i];
    cout << "\n";
    return 0;
}
