#include <bits/stdc++.h>
using namespace std;

class MinStackEncoded {
    stack<long long> st;
    long long mini = LLONG_MAX;
public:
    void push(int val) {
        long long v = val;
        if (st.empty()) {
            mini = v;
            st.push(v);
        } else if (v >= mini) {
            st.push(v);
        } else {
            st.push(2 * v - mini); // Encoded value is strictly < v < new mini
            mini = v;
        }
    }
    void pop() {
        if (st.empty()) return;
        long long x = st.top();
        st.pop();
        if (x < mini) {
            mini = 2 * mini - x; // Recover previous minimum cleanly
        }
    }
    int top() const {
        if (st.empty()) return -1;
        long long x = st.top();
        return (int)(x >= mini ? x : mini);
    }
    int getMin() const { return st.empty() ? -1 : (int)mini; }
};

int main() {
    MinStackEncoded s;
    s.push(-2); s.push(0); s.push(-3);
    cout << s.getMin() << " ";
    s.pop();
    cout << s.top() << " " << s.getMin() << "\n";
    s.push(INT_MIN);
    cout << s.top() << " " << s.getMin() << "\n";
    return 0;
}
