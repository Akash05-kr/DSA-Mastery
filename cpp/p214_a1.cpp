#include <bits/stdc++.h>
using namespace std;

int trapBrute(const vector<int>& height) {
    int n = (int)height.size(), water = 0;
    for (int i = 0; i < n; i++) {
        int maxL = 0, maxR = 0;
        for (int j = 0; j <= i; j++) maxL = max(maxL, height[j]);
        for (int j = i; j < n; j++) maxR = max(maxR, height[j]);
        water += min(maxL, maxR) - height[i];
    }
    return water;
}

int main() {
    cout << trapBrute({0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}) << "\n";
    return 0;
}
