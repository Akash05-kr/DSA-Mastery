#include <bits/stdc++.h>
using namespace std;

void insertSortedDesc(stack<int>& s, int x) {
    if (s.empty() || s.top() <= x) {
        s.push(x);
        return;
    }
    int temp = s.top();
    s.pop();
    insertSortedDesc(s, x);
    s.push(temp);
}

void sortStack(stack<int>& s) {
    if (s.empty()) return;
    int temp = s.top();
    s.pop();
    sortStack(s);
    insertSortedDesc(s, temp);
}

int main() {
    stack<int> s;
    for (int x : {4, 1, 3, 2}) s.push(x);
    sortStack(s);
    while (!s.empty()) { cout << s.top() << " "; s.pop(); }
    cout << "\n";
    return 0;
}
