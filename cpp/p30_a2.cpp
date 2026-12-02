#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int removeDuplicates(vector<int>& nums) {
    if (nums.empty()) return 0;
    int i = 0;  // index of the last unique value
    for (int j = 1; j < (int)nums.size(); j++) {
        if (nums[j] != nums[i]) {  // a new value (sorted: equal ones are adjacent)
            i++;
            nums[i] = nums[j];  // place it right after the last unique value
        }
    }
    return i + 1;  // count of unique values
}

int main() {
    vector<vector<int>> tests = {{0, 0, 1, 1, 1, 2, 2, 3, 3, 4}, {}, {1}, {1, 1, 1}, {1, 2, 3}, {-3, -3, 0, 0, 5}};
    for (auto a : tests) {
        string before = show(a);
        int k = removeDuplicates(a);
        a.resize(k);
        cout << before << " -> k = " << k << ", first k: " << show(a) << "\n";
    }
    return 0;
}
