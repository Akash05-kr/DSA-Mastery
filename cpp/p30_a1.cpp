#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int removeDuplicatesSet(vector<int>& nums) {
    unordered_set<int> seen;
    int index = 0;  // next write position
    for (int num : nums) {
        if (seen.insert(num).second)  // insert() reports whether num was new
            nums[index++] = num;  // writes never overtake the read position
    }
    return index;
}

int main() {
    vector<vector<int>> tests = {{0, 0, 1, 1, 1, 2, 2, 3, 3, 4}, {}, {1}, {1, 1, 1}, {1, 2, 3}, {-3, -3, 0, 0, 5}};
    for (auto a : tests) {
        string before = show(a);
        int k = removeDuplicatesSet(a);
        a.resize(k);
        cout << before << " -> k = " << k << ", first k: " << show(a) << "\n";
    }
    return 0;
}
