#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> intersectionTwoPointerMulti(const vector<int>& a, const vector<int>& b) {
    vector<int> result;
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] == b[j]) { result.push_back(a[i]); i++; j++; }  // pair the two copies
        else if (a[i] < b[j]) i++;  // a[i] is too small to appear in b
        else j++;  // b[j] is too small to appear in a
    }
    return result;
}

vector<int> intersectionTwoPointerUnique(const vector<int>& a, const vector<int>& b) {
    vector<int> result;
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] == b[j]) {
            int value = a[i];
            if (result.empty() || result.back() != value) result.push_back(value);
            while (i < a.size() && a[i] == value) i++;  // skip every copy in a
            while (j < b.size() && b[j] == value) j++;  // and in b
        } else if (a[i] < b[j]) i++;
        else j++;
    }
    return result;
}

int main() {
    vector<pair<vector<int>, vector<int>>> tests = {
        {{1, 2, 2, 3}, {2, 2, 2}}, {{1, 2, 2, 3, 3, 4, 5, 6}, {2, 3, 3, 5, 6, 6, 7}}, {{}, {1, 2}},
        {{1, 2}, {3, 4}}, {{1, 1}, {1, 1}}, {{1, 2, 3}, {}}};
    for (const auto& [a, b] : tests)
        cout << show(a) << " ^ " << show(b) << " -> multiset " << show(intersectionTwoPointerMulti(a, b)) << ", set " << show(intersectionTwoPointerUnique(a, b)) << "\n";
    return 0;
}
