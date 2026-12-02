#include <bits/stdc++.h>
using namespace std;

bool isValidBrackets(const string& s) {
    stack<char> st;
    for (char ch : s) {
        if (ch == '(' || ch == '{' || ch == '[') {
            st.push(ch);
        } else {
            if (st.empty()) return false;
            char top = st.top();
            st.pop();
            if ((ch == ')' && top != '(') ||
                (ch == '}' && top != '{') ||
                (ch == ']' && top != '[')) {
                return false;
            }
        }
    }
    return st.empty();
}

int main() {
    cout << (isValidBrackets("()[{}()]") ? "True" : "False") << "\n";
    cout << (isValidBrackets("[( )") ? "True" : "False") << "\n";
    cout << (isValidBrackets("([)]") ? "True" : "False") << "\n";
    return 0;
}
