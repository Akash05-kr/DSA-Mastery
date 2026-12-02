#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

pair<int, int> twoPass(const vector<int>& a) {
    if (a.empty()) return {-1, -1};
    long long small = LLONG_MAX, large = LLONG_MIN;
    for (int x : a) {  // pass 1: extremes
        small = min(small, (long long)x);
        large = max(large, (long long)x);
    }
    long long secondSmall = LLONG_MAX, secondLarge = LLONG_MIN;  // sentinels no int can equal
    for (int x : a) {  // pass 2: best value that is not the extreme
        if (x != small && x < secondSmall) secondSmall = x;
        if (x != large && x > secondLarge) secondLarge = x;
    }
    // never found: all values equal
    int ss = (secondSmall == LLONG_MAX) ? -1 : (int)secondSmall;
    int sl = (secondLarge == LLONG_MIN) ? -1 : (int)secondLarge;
    return {ss, sl};
}

int main() {
    vector<vector<int>> tests = {{1, 2, 4, 6, 7, 5}, {1, 2, 4, 5, 7, 7}, {3, 3}, {5}, {}, {2, 1},
                                 {INT_MAX, 1, INT_MAX}, {-5, -1, -3}};
    for (const auto& a : tests) {
        auto [ss, sl] = twoPass(a);
        cout << show(a) << " -> second smallest " << ss << ", second largest " << sl << "\n";
    }
    return 0;
}
