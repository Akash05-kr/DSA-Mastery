#include <bits/stdc++.h>
using namespace std;

static constexpr int MOD = 1000000007;

int solveRec(int i, int j, int isTrue, const string& exp) {
    if (i > j) return 0;
    if (i == j) return isTrue ? (exp[i] == 'T') : (exp[i] == 'F');
    long long ways = 0;
    for (int k = i + 1; k <= j - 1; k += 2) {
        long long lT = solveRec(i, k - 1, 1, exp);
        long long lF = solveRec(i, k - 1, 0, exp);
        long long rT = solveRec(k + 1, j, 1, exp);
        long long rF = solveRec(k + 1, j, 0, exp);
        if (exp[k] == '&') {
            ways += isTrue ? (lT * rT) : (lF * rT + lT * rF + lF * rF);
        } else if (exp[k] == '|') {
            ways += isTrue ? (lT * rT + lT * rF + lF * rT) : (lF * rF);
        } else {
            ways += isTrue ? (lT * rF + lF * rT) : (lT * rT + lF * rF);
        }
        ways %= MOD;
    }
    return static_cast<int>(ways);
}

int evaluateExp(const string& exp) {
    return solveRec(0, (int)exp.size() - 1, 1, exp);
}

int main() {
    cout << evaluateExp("F|T^F") << "\n";
    return 0;
}
