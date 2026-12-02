#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

// requires equally many positives and non-positives
vector<int> rearrangeOnePass(const vector<int>& a) {
    vector<int> result(a.size());
    size_t posIndex = 0, negIndex = 1;  // next free even / odd slot
    for (int x : a) {
        if (x > 0) { result[posIndex] = x; posIndex += 2; }
        else       { result[negIndex] = x; negIndex += 2; }
    }
    return result;
}

int main() {
    vector<vector<int>> tests = {{1, 2, -4, -5}, {3, 1, -2, -5, 2, -4}, {0, -1, 2, 3}, {}, {5, -5}, {-1, -2, 3, 4}};
    for (const auto& a : tests) cout << show(a) << " -> " << show(rearrangeOnePass(a)) << "\n";
    return 0;
}
