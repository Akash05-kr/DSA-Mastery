#include <bits/stdc++.h>
using namespace std;

int largestRectangleArea(const vector<int>& histo) {
    int n = (int)histo.size(), maxA = 0;
    stack<int> st;
    for (int i = 0; i <= n; i++) {
        while (!st.empty() && (i == n || histo[st.top()] >= histo[i])) {
            int height = histo[st.top()];
            st.pop();
            int width = st.empty() ? i : (i - st.top() - 1);
            maxA = max(maxA, height * width);
        }
        st.push(i);
    }
    return maxA;
}

int main() {
    cout << largestRectangleArea({2, 1, 5, 6, 2, 3}) << "\n";
    cout << largestRectangleArea({2, 4}) << "\n";
    return 0;
}
