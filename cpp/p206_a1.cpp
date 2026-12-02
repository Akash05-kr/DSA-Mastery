#include <bits/stdc++.h>
using namespace std;

string postfixToPrefix(const string& postfix) {
    stack<string> st;
    for (char c : postfix) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op2 = st.top(); st.pop();
            string op1 = st.top(); st.pop();
            st.push(string(1, c) + op1 + op2);
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << postfixToPrefix("abc*+d-") << "\n";
    return 0;
}
