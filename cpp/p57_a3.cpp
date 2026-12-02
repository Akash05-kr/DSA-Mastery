#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
string showList(const vector<vector<int>>& v) {
    if (v.empty()) return "(none)";
    string s;
    for (size_t i = 0; i < v.size(); i++) s += (i ? " " : "") + show(v[i]);
    return s;
}

vector<vector<int>> threeSum(vector<int> arr) {  // by value: the caller's array keeps its order
    int n = (int)arr.size();
    sort(arr.begin(), arr.end());
    vector<vector<int>> ans;
    for (int i = 0; i < n; i++) {
        // same first value gives the same triplets
        if (i > 0 && arr[i] == arr[i - 1]) continue;
        int j = i + 1, k = n - 1;
        while (j < k) {
            long long sum = (long long)arr[i] + arr[j] + arr[k];  // long long: no wrap-around
            if (sum < 0) j++;  // need a larger sum
            else if (sum > 0) k--;  // need a smaller sum
            else {
                ans.push_back({arr[i], arr[j], arr[k]});
                j++; k--;
                while (j < k && arr[j] == arr[j - 1]) j++;  // skip duplicate second values
                while (j < k && arr[k] == arr[k + 1]) k--;  // skip duplicate third values
            }
        }
    }
    return ans;
}

int main() {
    vector<vector<int>> tests = {{-1, 0, 1, 2, -1, -4}, {0, 0, 0}, {0, 0, 0, 0}, {1, 2, 3}, {}, {-2, 0, 0, 2, 2},
        {-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6}, {INT_MAX, INT_MAX, 2}, {-1, -1, -1, 2, 2}, {3, 0, -2, -1, 1, 2}};
    for (const auto& a : tests) cout << show(a) << " -> " << showList(threeSum(a)) << "\n";
    return 0;
}
