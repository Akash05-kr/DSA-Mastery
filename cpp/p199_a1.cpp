#include <bits/stdc++.h>
using namespace std;

struct SNode {
    int val;
    SNode* next;
    SNode(int x, SNode* n = nullptr) : val(x), next(n) {}
};

class LinkedListStack {
    SNode* head = nullptr;
    int sz = 0;
public:
    ~LinkedListStack() { while (head) { SNode* t = head; head = head->next; delete t; } }
    void push(int x) { head = new SNode(x, head); sz++; }
    int pop() {
        if (!head) return -1;
        int val = head->val;
        SNode* tmp = head;
        head = head->next;
        delete tmp;
        sz--;
        return val;
    }
    int top() const { return head ? head->val : -1; }
    bool isEmpty() const { return sz == 0; }
};

int main() {
    LinkedListStack st;
    st.push(3); st.push(7);
    cout << st.pop() << " " << st.top() << " " << (st.isEmpty() ? "true" : "false") << "\n";
    return 0;
}
