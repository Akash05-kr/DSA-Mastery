#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int missingBrute(const vector<int>& a, int N) {
    for (int i = 1; i <= N; i++) {
        bool found = false;
        for (int x : a)
            if (x == i) { found = true; break; }  // linear search for i
        if (!found) return i;
    }
    return -1;  // not reached for valid input
}

int main() {
    vector<pair<int, vector<int>>> tests = {{5, {1, 2, 4, 5}}, {1, {}}, {2, {2}}, {2, {1}},
        {10, {1, 2, 3, 4, 5, 6, 7, 8, 9}}, {10, {2, 3, 4, 5, 6, 7, 8, 9, 10}}, {6, {3, 1, 6, 5, 2}}};
    for (const auto& [N, a] : tests)
        cout << "N = " << N << ", " << show(a) << " -> " << missingBrute(a, N) << "\n";
    return 0;
}
