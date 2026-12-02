#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> leaders(const vector<int>& a) {
    vector<int> result;
    if (a.empty()) return result;  // the source reads arr[n-1] even when n = 0
    int maxSoFar = a.back();  // the last element is always a leader
    result.push_back(maxSoFar);
    for (int i = (int)a.size() - 2; i >= 0; i--) {
        if (a[i] > maxSoFar) {  // strictly greater than everything to its right
            result.push_back(a[i]);
            maxSoFar = a[i];
        }
    }
    reverse(result.begin(), result.end());  // collected right to left, report left to right
    return result;
}

int main() {
    vector<vector<int>> tests = {{10, 22, 12, 3, 0, 6}, {16, 17, 4, 3, 5, 2}, {1, 2, 3, 4}, {4, 3, 2, 1}, {5, 5, 5}, {}, {7}};
    for (const auto& a : tests) cout << show(a) << " -> " << show(leaders(a)) << "\n";
    return 0;
}
