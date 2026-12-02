#include <bits/stdc++.h>
using namespace std;

int trapWater(const vector<int>& height) {
    int n = (int)height.size();
    int left = 0, right = n - 1;
    int maxLeft = 0, maxRight = 0, water = 0;
    while (left <= right) {
        if (height[left] <= height[right]) {
            if (height[left] >= maxLeft) maxLeft = height[left];
            else water += maxLeft - height[left];
            left++;
        } else {
            if (height[right] >= maxRight) maxRight = height[right];
            else water += maxRight - height[right];
            right--;
        }
    }
    return water;
}

int main() {
    cout << trapWater({0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1}) << "\n";
    cout << trapWater({4, 2, 0, 3, 2, 5}) << "\n";
    return 0;
}
