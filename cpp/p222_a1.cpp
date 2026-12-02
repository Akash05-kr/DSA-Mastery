#include <bits/stdc++.h>
using namespace std;

vector<int> stockSpanBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n);
    for (int i = 0; i < n; i++) {
        int span = 0;
        for (int j = i; j >= 0 && arr[j] <= arr[i]; j--) span++;
        ans[i] = span;
    }
    return ans;
}

int main() {
    auto r = stockSpanBrute({120, 100, 60, 80, 90, 110, 115});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\n";
    return 0;
}
