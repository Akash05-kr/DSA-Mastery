#include <bits/stdc++.h>
using namespace std;

int largestRectTwoPass(const vector<int>& h) {
    int n = (int)h.size();
    vector<int> left(n), right(n);
    stack<int> st;
    for (int i = 0; i < n; i++) {
        while (!st.empty() && h[st.top()] >= h[i]) st.pop();
        left[i] = st.empty() ? 0 : st.top() + 1;
        st.push(i);
    }
    while (!st.empty()) st.pop();
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && h[st.top()] >= h[i]) st.pop();
        right[i] = st.empty() ? n - 1 : st.top() - 1;
        st.push(i);
    }
    int maxA = 0;
    for (int i = 0; i < n; i++) maxA = max(maxA, h[i] * (right[i] - left[i] + 1));
    return maxA;
}

int main() {
    cout << largestRectTwoPass({2, 1, 5, 6, 2, 3}) << "\n";
    return 0;
}
