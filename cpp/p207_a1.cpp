#include <bits/stdc++.h>
using namespace std;

string postfixToInfix(const string& postfix) {
    stack<string> st;
    for (char c : postfix) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op2 = st.top(); st.pop();
            string op1 = st.top(); st.pop();
            st.push("(" + op1 + c + op2 + ")");
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << postfixToInfix("ab+c*") << "\n";
    return 0;
}
