#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> secondSmallestLargest(const vector<int>& a) {
    long long small = LLONG_MAX, secondSmall = LLONG_MAX;  // sentinels: no int equals these
    long long large = LLONG_MIN, secondLarge = LLONG_MIN;
    for (int x : a) {
        if (x < small) { secondSmall = small; small = x; }  // new minimum
        // between small and secondSmall
        else if (x < secondSmall && x != small) secondSmall = x;
        if (x > large) { secondLarge = large; large = x; }  // new maximum
        // between secondLarge and large
        else if (x > secondLarge && x != large) secondLarge = x;
    }
    // fewer than 2 distinct values
    int ss = (secondSmall == LLONG_MAX) ? -1 : (int)secondSmall;
    int sl = (secondLarge == LLONG_MIN) ? -1 : (int)secondLarge;
    return {ss, sl};
}

int main() {
    vector<vector<int>> tests = {{1, 2, 4, 6, 7, 5}, {1, 2, 4, 5, 7, 7}, {3, 3}, {5}, {}, {2, 1},
                                 {INT_MAX, 1, INT_MAX}, {-5, -1, -3}};
    for (const auto& a : tests) {
        auto [ss, sl] = secondSmallestLargest(a);
        cout << show(a) << " -> second smallest " << ss << ", second largest " << sl << "\n";
    }
    return 0;
}
