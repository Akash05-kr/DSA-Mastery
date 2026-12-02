#include <bits/stdc++.h>
using namespace std;

long long sumExtremes(const vector<int>& arr, bool findMax) {
    int n = (int)arr.size();
    vector<int> rightBound(n, n), leftBound(n, -1);
    stack<int> st;
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && (findMax ? arr[st.top()] <= arr[i] : arr[st.top()] >= arr[i])) st.pop();
        rightBound[i] = st.empty() ? n : st.top();
        st.push(i);
    }
    while (!st.empty()) st.pop();
    for (int i = 0; i < n; i++) {
        while (!st.empty() && (findMax ? arr[st.top()] < arr[i] : arr[st.top()] > arr[i])) st.pop();
        leftBound[i] = st.empty() ? -1 : st.top();
        st.push(i);
    }
    long long ans = 0;
    for (int i = 0; i < n; i++) {
        ans += (long long)(i - leftBound[i]) * (rightBound[i] - i) * arr[i];
    }
    return ans;
}

long long subArrayRanges(const vector<int>& arr) {
    return sumExtremes(arr, true) - sumExtremes(arr, false);
}

int main() {
    cout << subArrayRanges({1, 2, 3}) << "\n";
    cout << subArrayRanges({4, -2, -3, 4, 1}) << "\n";
    return 0;
}
