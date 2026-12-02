#include <bits/stdc++.h>
using namespace std;

vector<int> nextGreaterCircular(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    stack<int> st;
    for (int i = 2 * n - 1; i >= 0; i--) {
        int idx = i % n;
        while (!st.empty() && st.top() <= arr[idx]) st.pop();
        if (i < n && !st.empty()) ans[idx] = st.top();
        st.push(arr[idx]);
    }
    return ans;
}

int main() {
    auto res = nextGreaterCircular({5, 7, 1, 7, 6, 0});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
