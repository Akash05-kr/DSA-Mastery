#include <bits/stdc++.h>
using namespace std;

int prioPrefix(char c) {
    if (c == '^') return 3;
    if (c == '*' || c == '/') return 2;
    if (c == '+' || c == '-') return 1;
    return -1;
}

string infixToPrefix(string infix) {
    reverse(infix.begin(), infix.end());
    for (char& c : infix) {
        if (c == '(') c = ')';
        else if (c == ')') c = '(';
    }
    stack<char> st;
    string out;
    for (char c : infix) {
        if (c == ' ') continue;
        if (isalnum((unsigned char)c)) {
            out += c;
        } else if (c == '(') {
            st.push(c);
        } else if (c == ')') {
            while (!st.empty() && st.top() != '(') { out += st.top(); st.pop(); }
            if (!st.empty()) st.pop();
        } else {
            // Reversed infix flips associativity: pop ^ on ==, pop +-*/ strictly on <
            while (!st.empty() && st.top() != '(' &&
                   (prioPrefix(c) < prioPrefix(st.top()) || (prioPrefix(c) == prioPrefix(st.top()) && c == '^'))) {
                out += st.top();
                st.pop();
            }
            st.push(c);
        }
    }
    while (!st.empty()) { out += st.top(); st.pop(); }
    reverse(out.begin(), out.end());
    return out;
}

int main() {
    cout << infixToPrefix("x+y*z/w+u") << "\n";
    cout << infixToPrefix("(p+q)*(m-n)") << "\n";
    cout << infixToPrefix("a^b^c") << "\n"; // Expect ^a^bc
    return 0;
}
