#include <bits/stdc++.h>
using namespace std;

vector<int> nextGreaterElement(const vector<int>& nums) {
    int n = (int)nums.size();
    vector<int> res(n, -1);
    stack<int> st; // Monotonic strictly decreasing stack (from bottom to top)
    for (int i = n - 1; i >= 0; i--) {
        while (!st.empty() && st.top() <= nums[i]) st.pop();
        if (!st.empty()) res[i] = st.top();
        st.push(nums[i]);
    }
    return res;
}

int main() {
    for (int x : nextGreaterElement({1, 3, 2, 4})) cout << x << " ";
    cout << "\n";
    for (int x : nextGreaterElement({6, 8, 0, 1, 3})) cout << x << " ";
    cout << "\n";
    return 0;
}
