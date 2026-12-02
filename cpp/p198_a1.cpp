#include <bits/stdc++.h>
using namespace std;

class QueueCostlyPush {
    stack<int> s1, s2;
public:
    void push(int x) {
        while (!s1.empty()) { s2.push(s1.top()); s1.pop(); }
        s1.push(x);
        while (!s2.empty()) { s1.push(s2.top()); s2.pop(); }
    }
    int pop() {
        if (s1.empty()) return -1;
        int v = s1.top(); s1.pop();
        return v;
    }
    int peek() const { return s1.empty() ? -1 : s1.top(); }
    bool isEmpty() const { return s1.empty(); }
};

int main() {
    QueueCostlyPush q;
    q.push(4); q.push(8);
    cout << q.pop() << " " << q.peek() << " " << (q.isEmpty() ? "true" : "false") << "\n";
    return 0;
}
