#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

struct Result { long long sum; int start, end; };

Result kadane(const vector<int>& a) {  // a must be non-empty
    long long best = LLONG_MIN, sum = 0;
    int start = 0, ansStart = -1, ansEnd = -1;
    for (int i = 0; i < (int)a.size(); i++) {
        if (sum == 0) start = i;  // a fresh subarray begins here
        sum += a[i];
        // record BEFORE resetting
        if (sum > best) { best = sum; ansStart = start; ansEnd = i; }
        if (sum < 0) sum = 0;  // a negative prefix never helps: drop it
    }
    return {best, ansStart, ansEnd};
}

long long bruteForBest(const vector<int>& a) {  // reference for the cross-check
    long long best = LLONG_MIN;
    for (size_t i = 0; i < a.size(); i++) {
        long long s = 0;
        for (size_t j = i; j < a.size(); j++) { s += a[j]; best = max(best, s); }
    }
    return best;
}

int main() {
    vector<vector<int>> tests = {{-2, 1, -3, 4, -1, 2, 1, -5, 4}, {-3, -1, -2}, {5}, {-2, -1}, {1, 2, 3},
                                 {2000000000, 2000000000}, {-5, 4, -1, 7, -3}, {0, 0, 0}};
    for (const auto& a : tests) {
        Result r = kadane(a);
        cout << show(a) << " -> " << r.sum << ", subarray "
             << show(vector<int>(a.begin() + r.start, a.begin() + r.end + 1)) << "\n";
    }
    mt19937 rng(5);  // randomised cross-check, also verifies the subarray sum
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(1 + rng() % 12);
        for (int& x : a) x = (int)(rng() % 101) - 50;
        Result r = kadane(a);
        long long check = 0;
        for (int i = r.start; i <= r.end; i++) check += a[i];
        if (r.sum != bruteForBest(a) || check != r.sum) ok = false;
    }
    cout << "random cross-check (2000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
