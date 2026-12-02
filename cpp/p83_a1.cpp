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

int minDaysLinear(const vector<int>& arr, int m, int k) {  // arr non-empty
    if (1LL * m * k > (long long)arr.size()) return -1;  // not enough roses
    int lo = *min_element(arr.begin(), arr.end()), hi = *max_element(arr.begin(), arr.end());
    for (int day = lo; day <= hi; day++)
        if (possible(arr, day, m, k)) return day;  // the first feasible day is the minimum
    return -1;
}

int main() {
    vector<tuple<vector<int>, int, int>> tests = {
        {{7, 7, 7, 7, 13, 11, 12, 7}, 2, 3}, {{1, 10, 3, 10, 2}, 3, 1}, {{1, 10, 3, 10, 2}, 3, 2}, {{7, 7, 7, 7, 12, 7, 7}, 2, 3},
        {{1000000000, 1000000000}, 1, 1}, {{5}, 1, 1}, {{2, 4, 6, 8}, 2, 2}, {{5, 5, 5, 5}, 1, 4}};
    for (const auto& [arr, m, k] : tests)
        cout << show(arr) << ", m = " << m << ", k = " << k << " -> " << minDaysLinear(arr, m, k) << "\n";
    return 0;
}
