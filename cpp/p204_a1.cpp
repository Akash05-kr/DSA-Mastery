#include <bits/stdc++.h>
using namespace std;

string prefixToInfix(const string& prefix) {
    stack<string> st;
    for (int i = (int)prefix.size() - 1; i >= 0; i--) {
        char c = prefix[i];
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            st.push(string(1, c));
        } else {
            string op1 = st.top(); st.pop();
            string op2 = st.top(); st.pop();
            st.push("(" + op1 + c + op2 + ")");
        }
    }
    return st.empty() ? "" : st.top();
}

int main() {
    cout << prefixToInfix("*+ab-cd") << "\n";
    return 0;
}
