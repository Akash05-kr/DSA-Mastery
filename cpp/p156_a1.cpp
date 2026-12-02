#include <bits/stdc++.h>
using namespace std;

void insertAtBottom(stack<int>& st, int val) {
    if (st.empty()) {
        st.push(val);
        return;
    }
    int topVal = st.top();
    st.pop();
    insertAtBottom(st, val);
    st.push(topVal);
}

void reverseStack(stack<int>& st) {
    if (st.empty()) return;
    int topVal = st.top();
    st.pop();
    reverseStack(st);
    insertAtBottom(st, topVal);
}

int main() {
    stack<int> st;
    for (int x : {4, 1, 3, 2}) st.push(x); // top is 2
    reverseStack(st);
    while (!st.empty()) { cout << st.top() << " "; st.pop(); }
    cout << "\n";
    return 0;
}
