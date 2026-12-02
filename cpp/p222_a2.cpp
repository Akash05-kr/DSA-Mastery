#include <bits/stdc++.h>
using namespace std;

vector<int> stockSpan(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n);
    stack<int> st; // Decreasing prices (stores day indices)
    for (int i = 0; i < n; i++) {
        while (!st.empty() && arr[st.top()] <= arr[i]) st.pop();
        ans[i] = st.empty() ? (i + 1) : (i - st.top());
        st.push(i);
    }
    return ans;
}

int main() {
    auto r = stockSpan({120, 100, 60, 80, 90, 110, 115});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\n";
    return 0;
}
