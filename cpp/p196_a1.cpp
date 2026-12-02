#include <bits/stdc++.h>
using namespace std;

class ArrayQueue {
    vector<int> arr;
    int start, end, curSize, maxSize;
public:
    ArrayQueue(int cap = 10) : arr(cap), start(-1), end(-1), curSize(0), maxSize(cap) {}
    void push(int x) {
        if (curSize == maxSize) { cout << "Queue is full\n"; return; }
        if (curSize == 0) { start = 0; end = 0; }
        else end = (end + 1) % maxSize;
        arr[end] = x;
        curSize++;
    }
    int pop() {
        if (isEmpty()) return -1;
        int val = arr[start];
        if (curSize == 1) { start = -1; end = -1; }
        else start = (start + 1) % maxSize;
        curSize--;
        return val;
    }
    int peek() const { return isEmpty() ? -1 : arr[start]; }
    bool isEmpty() const { return curSize == 0; }
};

int main() {
    ArrayQueue q(3);
    q.push(5); q.push(10);
    cout << q.peek() << " " << q.pop() << " " << (q.isEmpty() ? "true" : "false") << "\n";
    q.push(20); q.push(30); q.push(40);
    cout << q.pop() << " " << q.pop() << " " << q.pop() << "\n";
    return 0;
}
