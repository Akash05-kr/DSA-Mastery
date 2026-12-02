#include <bits/stdc++.h>
using namespace std;

vector<int> nextSmaller(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    stack<int> st; // Monotonic strictly increasing stack
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && st.top() >= arr[i]) st.pop();
        if (!st.empty()) ans[i] = st.top();
        st.push(arr[i]);
    }
    return ans;
}

int main() {
    auto res = nextSmaller({4, 8, 5, 2, 25});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
