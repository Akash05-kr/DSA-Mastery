#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int kthMissingLinear(const vector<int>& vec, int k) {
    for (int x : vec) {
        if (x <= k) k++;  // x occupies a slot among the first k candidates: the answer moves up
        else break;  // all later elements are larger than the answer
    }
    return k;
}

int main() {
    vector<pair<vector<int>, int>> tests = {{{4, 7, 9, 10}, 5}, {{2, 3, 4, 7, 11}, 5}, {{1, 2, 3, 4}, 2}, {{4, 7, 9, 10}, 1}, {{4, 7, 9, 10}, 4},
                                            {{4, 7, 9, 10}, 7}, {{5, 6, 7, 8}, 3}, {{}, 3}, {{1}, 1}};
    for (const auto& [a, k] : tests) cout << show(a) << ", k = " << k << " -> " << kthMissingLinear(a, k) << "\n";
    return 0;
}
