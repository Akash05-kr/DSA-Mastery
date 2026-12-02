#include <bits/stdc++.h>
using namespace std;

bool isMinHeap(const vector<int>& nums) {
    int n = (int)nums.size();
    for (int i = 0; i <= (n / 2) - 1; i++) {
        int left = 2 * i + 1, right = 2 * i + 2;
        if (left < n && nums[i] > nums[left]) return false;
        if (right < n && nums[i] > nums[right]) return false;
    }
    return true;
}

int main() {
    cout << boolalpha << isMinHeap({10, 20, 30, 21, 23}) << "\n";
    cout << boolalpha << isMinHeap({10, 20, 30, 25, 15}) << "\n";
    return 0;
}
