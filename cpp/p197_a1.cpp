#include <bits/stdc++.h>
using namespace std;

class QueueStack {
    queue<int> q;
public:
    void push(int x) {
        int s = (int)q.size();
        q.push(x);
        for (int i = 0; i < s; i++) {
            q.push(q.front());
            q.pop();
        }
    }
    int pop() {
        if (q.empty()) return -1;
        int val = q.front();
        q.pop();
        return val;
    }
    int top() const { return q.empty() ? -1 : q.front(); }
    bool isEmpty() const { return q.empty(); }
};

int main() {
    QueueStack st;
    st.push(4);
    st.push(8);
    cout << st.pop() << " " << st.top() << " " << (st.isEmpty() ? "true" : "false") << "\n";
    return 0;
}
