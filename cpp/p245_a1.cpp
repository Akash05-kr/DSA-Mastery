#include <bits/stdc++.h>
using namespace std;

vector<int> rankBrute(const vector<int>& arr) {
    int n = (int)arr.size();
    vector<int> ans(n);
    for (int i = 0; i < n; i++) {
        unordered_set<int> smaller;
        for (int j = 0; j < n; j++) if (arr[j] < arr[i]) smaller.insert(arr[j]);
        ans[i] = (int)smaller.size() + 1;
    }
    return ans;
}

int main() {
    auto r = rankBrute({20, 15, 26, 2, 98, 6});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\n";
    return 0;
}
