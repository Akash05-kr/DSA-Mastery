#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> repMissFreq(const vector<int>& a) {
    int n = (int)a.size(), repeating = -1, missing = -1;
    vector<int> freq(n + 1, 0);  // a vector replaces the source's VLA with initializer
    for (int x : a) freq[x]++;
    for (int i = 1; i <= n; i++) {
        if (freq[i] == 2) repeating = i;
        else if (freq[i] == 0) missing = i;
    }
    return {repeating, missing};
}

int main() {
    vector<vector<int>> tests = {{3, 1, 2, 5, 4, 6, 7, 5}, {1, 1}, {2, 2}, {1, 2, 2, 4}, {4, 3, 6, 2, 1, 1}, {5, 3, 1, 4, 4}, {2, 3, 3, 1}};
    for (const auto& a : tests) {
        auto [rep, miss] = repMissFreq(a);
        cout << show(a) << " -> repeating " << rep << ", missing " << miss << "\n";
    }
    int n = 1000000;  // large input: 777 appears twice, 500000 is missing
    vector<int> big(n);
    for (int i = 0; i < n; i++) big[i] = i + 1;
    big[500000 - 1] = 777;
    auto [rep, miss] = repMissFreq(big);
    cout << "n = 1000000 (777 repeated, 500000 missing) -> repeating " << rep << ", missing " << miss << "\n";
    return 0;
}
