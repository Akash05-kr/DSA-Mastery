#include <bits/stdc++.h>
using namespace std;

class MinStackPair {
    stack<pair<int, int>> st;
public:
    void push(int val) {
        int mini = st.empty() ? val : min(val, st.top().second);
        st.push({val, mini});
    }
    void pop() { if (!st.empty()) st.pop(); }
    int top() const { return st.empty() ? -1 : st.top().first; }
    int getMin() const { return st.empty() ? -1 : st.top().second; }
};

int main() {
    MinStackPair s;
    s.push(-2); s.push(0); s.push(-3);
    cout << s.getMin() << " ";
    s.pop();
    cout << s.top() << " " << s.getMin() << "\n";
    return 0;
}
