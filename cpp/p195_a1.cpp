#include <bits/stdc++.h>
using namespace std;

class ArrayStack {
    vector<int> arr;
    int cap, topIdx;
public:
    ArrayStack(int size = 1000) : arr(size), cap(size), topIdx(-1) {}
    void push(int x) {
        if (topIdx >= cap - 1) { cout << "Stack overflow\n"; return; }
        arr[++topIdx] = x;
    }
    int pop() {
        if (isEmpty()) return -1;
        return arr[topIdx--];
    }
    int top() const {
        if (isEmpty()) return -1;
        return arr[topIdx];
    }
    bool isEmpty() const { return topIdx == -1; }
    int size() const { return topIdx + 1; }
};

int main() {
    ArrayStack st(4);
    st.push(5);
    st.push(10);
    cout << st.top() << " " << st.pop() << " " << (st.isEmpty() ? "true" : "false") << "\n";
    return 0;
}
