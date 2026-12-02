#include <bits/stdc++.h>
using namespace std;

int sumSubarrayMins(const vector<int>& arr) {
    int n = (int)arr.size();
    const long long MOD = 1000000007LL;
    vector<int> nse(n, n), psee(n, -1);
    stack<int> st;
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && arr[st.top()] >= arr[i]) st.pop();
        nse[i] = st.empty() ? n : st.top();
        st.push(i);
    }
    while (!st.empty()) st.pop();
    for (int i = 0; i < n; i++) {
        while (!st.empty() && arr[st.top()] > arr[i]) st.pop();
        psee[i] = st.empty() ? -1 : st.top();
        st.push(i);
    }
    long long total = 0;
    for (int i = 0; i < n; i++) {
        long long left = i - psee[i];
        long long right = nse[i] - i;
        total = (total + ((left * right) % MOD) * arr[i]) % MOD;
    }
    return (int)total;
}

int main() {
    cout << sumSubarrayMins({3, 1, 2, 5}) << "\n";
    cout << sumSubarrayMins({1, 1}) << "\n"; // Duplicate guard: 1 + 1 + 1 = 3!
    return 0;
}
