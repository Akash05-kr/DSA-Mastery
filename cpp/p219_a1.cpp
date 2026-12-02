#include <bits/stdc++.h>
using namespace std;

int largestRectBrute(const vector<int>& h) {
    int n = (int)h.size(), maxArea = 0;
    for (int i = 0; i < n; i++) {
        int minH = INT_MAX;
        for (int j = i; j < n; j++) {
            minH = min(minH, h[j]);
            maxArea = max(maxArea, minH * (j - i + 1));
        }
    }
    return maxArea;
}

int main() {
    cout << largestRectBrute({2, 1, 5, 6, 2, 3}) << "\n";
    return 0;
}
