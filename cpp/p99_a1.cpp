#include <bits/stdc++.h>
using namespace std;

string removeOuterParentheses(const string& s) {
    string result;
    result.reserve(s.size());
    int level = 0;
    for (char ch : s) {
        if (ch == '(') {
            if (level > 0) result += ch;
            level++;
        } else if (ch == ')') {
            level--;
            if (level > 0) result += ch;
        }
    }
    return result;
}

int main() {
    cout << removeOuterParentheses("((()))") << "\n";
    cout << removeOuterParentheses("()(()())(())") << "\n";
    cout << removeOuterParentheses("()()") << "\n";
    return 0;
}
