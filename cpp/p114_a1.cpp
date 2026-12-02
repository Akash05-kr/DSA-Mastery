#include <bits/stdc++.h>
using namespace std;

int minReversalsToBalance(const string& expr) {
    if (expr.size() % 2 != 0) return -1;
    int openBrackets = 0, closeBrackets = 0;
    for (char ch : expr) {
        if (ch == '(') openBrackets++;
        else if (openBrackets > 0) openBrackets--;
        else closeBrackets++;
    }
    return (openBrackets + 1) / 2 + (closeBrackets + 1) / 2;
}

int main() {
    cout << minReversalsToBalance(")(())(((") << "\n";
    cout << minReversalsToBalance("(()((()(())((") << "\n";
    cout << minReversalsToBalance("}}{{") << "\n";
    return 0;
}
