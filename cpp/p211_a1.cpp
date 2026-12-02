#include <bits/stdc++.h>
using namespace std;

vector<int> nextSmallerBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n, -1);
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[i]) { ans[i] = arr[j]; break; }
        }
    }
    return ans;
}

int main() {
    auto res = nextSmallerBrute({4, 8, 5, 2, 25});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
