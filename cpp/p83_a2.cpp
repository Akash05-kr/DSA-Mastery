#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}
// can we make m bouquets by `day`?
bool possible(const vector<int>& arr, int day, int m, int k) {
    int count = 0, bouquets = 0;  // count = current run of adjacent bloomed roses
    for (int bloom : arr) {
        if (bloom <= day) {
            count++;
            if (count == k) { bouquets++; count = 0; }  // a full bouquet: start a new run
        } else {
            count = 0;  // an unbloomed rose breaks adjacency
        }
    }
    return bouquets >= m;
}

int minDays(const vector<int>& arr, int m, int k) {  // arr non-empty
    // 64-bit product: m * k may overflow int
    if (1LL * m * k > (long long)arr.size()) return -1;
    int low = *min_element(arr.begin(), arr.end());
    int high = *max_element(arr.begin(), arr.end());
    int ans = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (possible(arr, mid, m, k)) {
            ans = mid;  // feasible: look for an earlier day
            high = mid - 1;
        } else {
            low = mid + 1;  // not enough bouquets yet: wait longer
        }
    }
    return ans;
}

int minDaysLinear(const vector<int>& arr, int m, int k) {  // reference for the cross-check
    if (1LL * m * k > (long long)arr.size()) return -1;
    for (int day = *min_element(arr.begin(), arr.end()); day <= *max_element(arr.begin(), arr.end()); day++)
        if (possible(arr, day, m, k)) return day;
    return -1;
}

int main() {
    vector<tuple<vector<int>, int, int>> tests = {
        {{7, 7, 7, 7, 13, 11, 12, 7}, 2, 3}, {{1, 10, 3, 10, 2}, 3, 1}, {{1, 10, 3, 10, 2}, 3, 2}, {{7, 7, 7, 7, 12, 7, 7}, 2, 3},
        {{1000000000, 1000000000}, 1, 1}, {{5}, 1, 1}, {{2, 4, 6, 8}, 2, 2}, {{5, 5, 5, 5}, 1, 4}};
    for (const auto& [arr, m, k] : tests)
        cout << show(arr) << ", m = " << m << ", k = " << k << " -> " << minDays(arr, m, k) << "\n";
    mt19937 rng(33);
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> arr(1 + rng() % 10);
        for (int& x : arr) x = 1 + rng() % 12;
        int m = 1 + rng() % 4, k = 1 + rng() % 4;
        if (minDays(arr, m, k) != minDaysLinear(arr, m, k)) ok = false;
    }
    cout << "random cross-check vs linear search over days (3000 cases): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
