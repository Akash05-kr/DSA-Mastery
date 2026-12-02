#include <bits/stdc++.h>
using namespace std;

int minPlatformsBrute(const vector<int>& arr, const vector<int>& dep) {
    int n = (int)arr.size(), ans = 0;
    for (int i = 0; i < n; i++) {
        int count = 1;
        for (int j = i + 1; j < n; j++) {
            if ((arr[i] >= arr[j] && arr[i] <= dep[j]) || (arr[j] >= arr[i] && arr[j] <= dep[i])) {
                count++;
            }
        }
        ans = max(ans, count);
    }
    return ans;
}

int main() {
    cout << minPlatformsBrute({900, 945, 955, 1100, 1500, 1800}, {920, 1200, 1130, 1150, 1900, 2000}) << "\n";
    return 0;
}
