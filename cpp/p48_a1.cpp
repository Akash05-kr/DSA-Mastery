#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void generate(vector<vector<int>>& res, vector<int>& arr, int idx) {
    // a full arrangement is ready
    if (idx == (int)arr.size() - 1) { res.push_back(arr); return; }
    for (int i = idx; i < (int)arr.size(); i++) {
        swap(arr[idx], arr[i]);  // choose arr[i] for position idx
        generate(res, arr, idx + 1);
        swap(arr[idx], arr[i]);  // backtrack
    }
}

void nextPermutation(vector<int>& arr) {
    if (arr.empty()) return;
    vector<vector<int>> res;
    vector<int> work = arr;
    generate(res, work, 0);
    sort(res.begin(), res.end());
    // duplicates in the input create repeated permutations
    res.erase(unique(res.begin(), res.end()), res.end());
    auto it = find(res.begin(), res.end(), arr);
    // wrap around after the last permutation
    arr = (it + 1 == res.end()) ? res.front() : *(it + 1);
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3}, {3, 2, 1}, {2, 4, 1, 7, 5, 0}, {1, 1, 5}, {1, 1, 2}, {}, {1}, {1, 3, 2},
                                 {5, 4, 7, 5, 3, 2}, {2, 2, 2}};
    for (auto a : tests) {
        string before = show(a);
        nextPermutation(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
