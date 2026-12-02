#include <bits/stdc++.h>
using namespace std;

class AmortizedStackQueue {
    stack<int> input, output;
    void shift() {
        if (output.empty()) {
            while (!input.empty()) { output.push(input.top()); input.pop(); }
        }
    }
public:
    void push(int x) { input.push(x); }
    int pop() {
        shift();
        if (output.empty()) return -1;
        int v = output.top(); output.pop();
        return v;
    }
    int peek() {
        shift();
        return output.empty() ? -1 : output.top();
    }
    bool isEmpty() const { return input.empty() && output.empty(); }
};

int main() {
    AmortizedStackQueue q;
    q.push(4); q.push(8); q.push(12);
    cout << q.pop() << " " << q.peek() << " " << (q.isEmpty() ? "true" : "false") << "\n";
    return 0;
}
