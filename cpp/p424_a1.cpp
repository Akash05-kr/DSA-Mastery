#include <bits/stdc++.h>
using namespace std;

class Solution {
    int largestRectangleArea(vector<int> heights) {
        stack<int> st;
        int maxArea = 0;
        heights.push_back(0);
        for (int i = 0; i < (int)heights.size(); i++) {
            while (!st.empty() && heights[i] < heights[st.top()]) {
                int h = heights[st.top()];
                st.pop();
                int w = st.empty() ? i : i - st.top() - 1;
                maxArea = max(maxArea, h * w);
            }
            st.push(i);
        }
        return maxArea;
    }
public:
    int maximalRectangle(const vector<vector<char>>& matrix) {
        if (matrix.empty() || matrix[0].empty()) return 0;
        int m = matrix[0].size(), maxArea = 0;
        vector<int> height(m, 0);
        for (const auto& row : matrix) {
            for (int i = 0; i < m; i++) {
                height[i] = (row[i] == '1') ? height[i] + 1 : 0;
            }
            maxArea = max(maxArea, largestRectangleArea(height));
        }
        return maxArea;
    }
};

int main() {
    vector<vector<char>> matrix = {
        {'1','0','1','0','0'},
        {'1','0','1','1','1'},
        {'1','1','1','1','1'},
        {'1','0','0','1','0'}
    };
    Solution sol;
    cout << sol.maximalRectangle(matrix) << "\n";
    return 0;
}
