#include <bits/stdc++.h>
using namespace std;

string prefixToPostfix(const string& prefix) {
    stack<string> st;
    for (int i = (int)prefix.size() - 1; i >= 0; i--) {
        char c = prefix[i];
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op1 = st.top(); st.pop();
            string op2 = st.top(); st.pop();
            st.push(op1 + op2 + c);
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << prefixToPostfix("*+ab-cd") << "\n";
    return 0;
}
