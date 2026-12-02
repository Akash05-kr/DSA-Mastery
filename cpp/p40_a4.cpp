#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int slidingWindow(const vector<int>& a, long long k) {  // valid for non-negative values only
    int n = (int)a.size(), left = 0, best = 0;
    long long sum = 0;
    for (int right = 0; right < n; right++) {
        sum += a[right];  // expand on the right
        // shrink from the left while too big
        while (left <= right && sum > k) sum -= a[left++];
        if (sum == k) best = max(best, right - left + 1);
    }
    return best;
}

int twoLoops(const vector<int>& a, long long k) {  // reference solution for the cross-check
    int n = (int)a.size(), best = 0;
    for (int i = 0; i < n; i++) {
        long long s = 0;
        for (int j = i; j < n; j++) { s += a[j]; if (s == k) best = max(best, j - i + 1); }
    }
    return best;
}

int main() {
    vector<pair<vector<int>, long long>> tests = {{{2, 3, 5, 1, 9}, 10}, {{1, 2, 3, 1, 1, 1, 1, 3, 3, 3}, 6}, {{}, 5},
        {{5}, 5}, {{5}, 3}, {{1, 2, 1}, 3}, {{1, 1, 1, 1}, 2}, {{0, 0, 1}, 1}};
    for (const auto& [a, k] : tests)
        cout << show(a) << ", k = " << k << " -> " << slidingWindow(a, k) << "\n";
    // randomised cross-check against the O(N^2) version (non-negative values)
    mt19937 rng(7);
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(rng() % 12);
        for (int& x : a) x = rng() % 6;
        long long k = rng() % 15;
        if (slidingWindow(a, k) != twoLoops(a, k)) ok = false;
    }
    cout << "random cross-check (2000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
