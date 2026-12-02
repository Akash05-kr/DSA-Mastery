#include <bits/stdc++.h>
using namespace std;

int minPlatforms(vector<int> arr, vector<int> dep) {
    int n = (int)arr.size();
    if (n == 0) return 0;
    sort(arr.begin(), arr.end());
    sort(dep.begin(), dep.end());
    int i = 1, j = 0, platforms = 1, maxPlatforms = 1;
    while (i < n && j < n) {
        if (arr[i] <= dep[j]) { // Equal arrival & departure needs separate platform!
            platforms++;
            i++;
        } else {
            platforms--;
            j++;
        }
        maxPlatforms = max(maxPlatforms, platforms);
    }
    return maxPlatforms;
}

int main() {
    cout << minPlatforms({900, 945, 955, 1100, 1500, 1800}, {920, 1200, 1130, 1150, 1900, 2000}) << "\n";
    return 0;
}
