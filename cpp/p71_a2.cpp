#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int findFloor(const vector<int>& arr, int x) {
    int low = 0, high = (int)arr.size() - 1, ans = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] <= x) {
            ans = arr[mid];  // a valid floor ...
            low = mid + 1;  // ... a larger valid one may be on the right
        } else {
            high = mid - 1;
        }
    }
    return ans;
}

int findCeil(const vector<int>& arr, int x) {
    int low = 0, high = (int)arr.size() - 1, ans = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] >= x) {
            ans = arr[mid];  // a valid ceil ...
            high = mid - 1;  // ... a smaller valid one may be on the left
        } else {
            low = mid + 1;
        }
    }
    return ans;
}

pair<int, int> floorCeil(const vector<int>& arr, int x) { return {findFloor(arr, x), findCeil(arr, x)}; }

int main() {
    vector<int> base = {3, 4, 4, 7, 8, 10};
    vector<pair<vector<int>, int>> tests = {{base, 5}, {base, 3}, {base, 2}, {base, 11}, {base, 10}, {{}, 4}, {{5}, 5}, {{5}, 6}};
    for (const auto& [a, x] : tests) {
        auto [fl, ce] = floorCeil(a, x);
        cout << show(a) << ", x = " << x << " -> floor " << fl << ", ceil " << ce << "\n";
    }
    return 0;
}
