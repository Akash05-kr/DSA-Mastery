#include <bits/stdc++.h>
using namespace std;

vector<int> twoSingleMap(const vector<int>& nums) {
    unordered_map<int, int> freq;
    for (int x : nums) freq[x]++;
    vector<int> ans;
    for (auto [val, cnt] : freq) if (cnt == 1) ans.push_back(val);
    sort(ans.begin(), ans.end());
    return ans;
}

int main() {
    auto res = twoSingleMap({1, 2, 1, 3, 5, 2});
    cout << res[0] << " " << res[1] << "\n";
    return 0;
}
