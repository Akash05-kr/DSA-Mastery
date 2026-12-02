#include <bits/stdc++.h>
using namespace std;

vector<int> nextGreaterCircularBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    for (int i = 0; i < n; i++) {
        for (int step = 1; step < n; step++) {
            int j = (i + step) % n;
            if (arr[j] > arr[i]) { ans[i] = arr[j]; break; }
        }
    }
    return ans;
}

int main() {
    for (int x : nextGreaterCircularBrute({5, 7, 1, 7, 6, 0})) cout << x << " ";
    cout << "\n";
    return 0;
}
