#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
long long ceilSum(const vector<int>& a, int d) {
    long long sum = 0;
    for (int x : a) sum += ((long long)x + d - 1) / d;  // integer ceil(x / d), 64-bit
    return sum;
}

int smallestDivisorLinear(const vector<int>& a, long long limit) {  // a non-empty
    if ((long long)a.size() > limit) return -1;  // every term is at least 1
    int maxVal = *max_element(a.begin(), a.end());
    for (int d = 1; d <= maxVal; d++)
        if (ceilSum(a, d) <= limit) return d;
    return maxVal;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{1, 2, 3, 4, 5}, 8}, {{44, 22, 33, 11, 1}, 5}, {{21212, 10101, 12121}, 1000000}, {{1, 2, 5, 9}, 6},
        {{5}, 1}, {{1, 1, 1}, 2}};
    for (const auto& [a, limit] : tests) cout << show(a) << ", limit = " << limit << " -> " << smallestDivisorLinear(a, limit) << "\n";
    return 0;
}
