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

vector<vector<int>> fourSumHash(const vector<int>& nums, int target) {
    int n = (int)nums.size();
    set<vector<int>> st;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            set<long long> seen;  // values nums[j+1 .. k-1]
            for (int k = j + 1; k < n; k++) {
                long long sum = (long long)nums[i] + nums[j] + nums[k];  // widen first
                long long fourth = (long long)target - sum;
                if (seen.count(fourth)) {
                    // fourth came from the array
                    vector<int> t = {nums[i], nums[j], nums[k], (int)fourth};
                    sort(t.begin(), t.end());
                    st.insert(t);
                }
                seen.insert(nums[k]);
            }
        }
    return vector<vector<int>>(st.begin(), st.end());
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{4, 3, 3, 4, 4, 2, 1, 2, 1, 1}, 9}, {{1, 0, -1, 0, -2, 2}, 0}, {{2, 2, 2, 2, 2}, 8}, {{}, 0},
        {{1, 2, 3}, 6}, {{2000000000, 2000000000, -2000000000, -2000000000}, 0}, {{0, 0, 0, 0}, 0},
        {{2000000000, 2000000000, 0, 0}, -294967296}, {{-3, -1, 0, 2, 4, 5}, 2}};
    for (const auto& [a, t] : tests) cout << show(a) << ", target = " << t << " -> " << showList(fourSumHash(a, t)) << "\n";
    return 0;
}
