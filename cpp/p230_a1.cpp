#include <bits/stdc++.h>
using namespace std;

int numSubarraysPrefixMap(const vector<int>& nums, int goal) {
    unordered_map<int, int> mp;
    mp[0] = 1;
    int sum = 0, count = 0;
    for (int x : nums) {
        sum += x;
        if (mp.count(sum - goal)) count += mp[sum - goal];
        mp[sum]++;
    }
    return count;
}

int main() {
    cout << numSubarraysPrefixMap({1, 0, 1, 0, 1}, 2) << "\n";
    return 0;
}
