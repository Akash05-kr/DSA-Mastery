#include <bits/stdc++.h>
using namespace std;

int histoMaxArea(const vector<int>& h) {
    int n = (int)h.size(), maxA = 0;
    stack<int> st;
    for (int i = 0; i <= n; i++) {
        while (!st.empty() && (i == n || h[st.top()] >= h[i])) {
            int height = h[st.top()];
            st.pop();
            int width = st.empty() ? i : (i - st.top() - 1);
            maxA = max(maxA, height * width);
        }
        st.push(i);
    }
    return maxA;
}

int maximalRectangle(const vector<vector<int>>& matrix) {
    if (matrix.empty() || matrix[0].empty()) return 0;
    int rows = (int)matrix.size(), cols = (int)matrix[0].size();
    vector<int> heights(cols, 0);
    int maxArea = 0;
    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            heights[c] = (matrix[r][c] == 1) ? heights[c] + 1 : 0;
        }
        maxArea = max(maxArea, histoMaxArea(heights));
    }
    return maxArea;
}

int main() {
    vector<vector<int>> mat = {
        {1, 0, 1, 0, 0},
        {1, 0, 1, 1, 1},
        {1, 1, 1, 1, 1},
        {1, 0, 0, 1, 0}
    };
    cout << maximalRectangle(mat) << "\n";
    return 0;
}
