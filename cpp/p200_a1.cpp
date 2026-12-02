#include <bits/stdc++.h>
using namespace std;

struct QNode {
    int val;
    QNode* next;
    QNode(int x) : val(x), next(nullptr) {}
};

class LinkedListQueue {
    QNode *start = nullptr, *end = nullptr;
    int sz = 0;
public:
    ~LinkedListQueue() { while (start) { QNode* t = start; start = start->next; delete t; } }
    void push(int x) {
        QNode* node = new QNode(x);
        if (!start) start = end = node;
        else { end->next = node; end = node; }
        sz++;
    }
    int pop() {
        if (!start) return -1;
        int val = start->val;
        QNode* tmp = start;
        start = start->next;
        if (!start) end = nullptr;
        delete tmp;
        sz--;
        return val;
    }
    int peek() const { return start ? start->val : -1; }
    bool isEmpty() const { return sz == 0; }
};

int main() {
    LinkedListQueue q;
    q.push(3); q.push(7);
    cout << q.peek() << " " << q.pop() << " " << (q.isEmpty() ? "true" : "false") << "\n";
    cout << q.pop() << " " << (q.isEmpty() ? "true" : "false") << "\n";
    return 0;
}
