#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

// requires a non-empty array of NON-NEGATIVE values
int singleHashArray(const vector<int>& a) {
    int maxi = *max_element(a.begin(), a.end());
    vector<int> hash(maxi + 1, 0);  // memory proportional to the largest value
    for (int x : a) hash[x]++;
    for (int x : a)
        if (hash[x] == 1) return x;
    return -1;
}

int main() {
    vector<vector<int>> tests = {{4, 1, 2, 1, 2}, {7}, {2, 2, 1}, {0, 3, 0}, {1, 1, 2, 3, 3}};
    for (const auto& a : tests) cout << show(a) << " -> " << singleHashArray(a) << "\n";
    return 0;
}
