#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int searchInsert(const vector<int>& arr, int x) {
    int low = 0, high = (int)arr.size() - 1;
    int ans = (int)arr.size();  // insert at the end if no element is >= x
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] >= x) {
            ans = mid;  // x could be inserted here ...
            high = mid - 1;  // ... or even earlier
        } else {
            low = mid + 1;
        }
    }
    return ans;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{1, 2, 4, 7}, 6}, {{1, 3, 5, 6}, 5}, {{1, 3, 5, 6}, 2}, {{1, 3, 5, 6}, 7}, {{1, 3, 5, 6}, 0}, {{}, 3},
                                            {{4}, 4}, {{4}, 1}};
    for (const auto& [a, x] : tests) cout << show(a) << ", x = " << x << " -> " << searchInsert(a, x) << "\n";
    return 0;
}
