#include <bits/stdc++.h>
using namespace std;

int precOp(char c) {
    if (c == '^') return 3;
    if (c == '*' || c == '/') return 2;
    if (c == '+' || c == '-') return 1;
    return -1;
}

string infixToPostfix(const string& s) {
    stack<char> st;
    string result;
    for (char c : s) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            result += c;
        } else if (c == '(') {
            st.push(c);
        } else if (c == ')') {
            while (!st.empty() && st.top() != '(') {
                result += st.top();
                st.pop();
            }
            if (!st.empty()) st.pop();
        } else {
            while (!st.empty() && st.top() != '(' &&
                   (precOp(c) < precOp(st.top()) || (precOp(c) == precOp(st.top()) && c != '^'))) {
                result += st.top();
                st.pop();
            }
            st.push(c);
        }
    }
    while (!st.empty()) {
        result += st.top();
        st.pop();
    }
    return result;
}

int main() {
    cout << infixToPostfix("(p+q)*(m-n)") << "\n";
    cout << infixToPostfix("(A+B)/(C-D)-(E*F)") << "\n";
    cout << infixToPostfix("a^b^c") << "\n"; // Right-associative: abc^^
    return 0;
}
