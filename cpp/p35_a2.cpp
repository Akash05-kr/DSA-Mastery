#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> unionTwoPointer(const vector<int>& a, const vector<int>& b) {
    vector<int> result;
    size_t i = 0, j = 0;
    auto add = [&](int x) {  // add x unless it repeats the last value in the union
        if (result.empty() || result.back() != x) result.push_back(x);
    };
    while (i < a.size() && j < b.size()) {
        if (a[i] <= b[j]) add(a[i++]);  // smaller (or equal) front element goes first
        else              add(b[j++]);
    }
    while (i < a.size()) add(a[i++]);  // leftovers of a (result may still be empty here)
    while (j < b.size()) add(b[j++]);  // leftovers of b
    return result;
}

int main() {
    vector<pair<vector<int>, vector<int>>> tests = {
        {{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, {2, 3, 4, 4, 5, 11, 12}}, {{}, {}}, {{1, 2}, {}}, {{}, {3, 3}},
        {{1, 1, 2}, {1, 1, 2}}, {{1, 3, 5}, {2, 4, 6}}, {{1, 2, 3}, {7, 8}}};
    for (const auto& [a, b] : tests)
        cout << show(a) << " U " << show(b) << " -> " << show(unionTwoPointer(a, b)) << "\n";
    return 0;
}
