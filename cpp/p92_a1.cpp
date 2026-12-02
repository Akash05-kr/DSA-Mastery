#include <bits/stdc++.h>
using namespace std;

double findMedianBrute(const vector<int>& a, const vector<int>& b) {
    vector<int> merged;
    merged.reserve(a.size() + b.size());
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] <= b[j]) merged.push_back(a[i++]);
        else merged.push_back(b[j++]);
    }
    while (i < a.size()) merged.push_back(a[i++]);
    while (j < b.size()) merged.push_back(b[j++]);
    size_t n = merged.size();
    if (n == 0) return 0.0;
    if (n % 2 == 1) return (double)merged[n / 2];
    return ((double)merged[n / 2 - 1] + merged[n / 2]) / 2.0;
}

int main() {
    cout << findMedianBrute({2, 4, 6}, {1, 3, 5}) << "\n";
    cout << findMedianBrute({2, 4, 6}, {1, 3}) << "\n";
    cout << findMedianBrute({}, {1}) << "\n";
    return 0;
}
