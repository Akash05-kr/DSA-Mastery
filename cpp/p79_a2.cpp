#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int peakBinary(const vector<int>& a) {  // non-empty, adjacent elements different
    int low = 0, high = (int)a.size() - 1;
    while (low < high) {
        int mid = low + (high - low) / 2;  // mid < high, so a[mid + 1] exists
        if (a[mid] > a[mid + 1]) high = mid;  // going downhill: a peak is at mid or to its left
        else low = mid + 1;  // going uphill: a peak is to the right
    }
    return low;  // low == high: a peak
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3, 4, 5, 6, 7, 8, 5, 1}, {1, 2, 1, 3, 5, 6, 4}, {5}, {1, 2}, {2, 1}, {1, 3, 2}, {3, 1, 2}, {1, 2, 3}, {3, 2, 1}};
    for (const auto& a : tests) {
        int i = peakBinary(a);
        cout << show(a) << " -> index " << i << " (value " << a[i] << ")\n";
    }
    mt19937 rng(25);  // validity check on random arrays whose neighbours differ
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> a(1 + rng() % 12);
        for (size_t i = 0; i < a.size(); i++) {
            // adjacent elements must differ
            do { a[i] = (int)(rng() % 20); } while (i > 0 && a[i] == a[i - 1]);
        }
        int i = peakBinary(a), n = (int)a.size();
        bool peak = (i == 0 || a[i] > a[i - 1]) && (i == n - 1 || a[i] > a[i + 1]);
        if (!peak) ok = false;
    }
    cout << "random validity check (3000 arrays): " << (ok ? "every returned index is a peak" : "NOT A PEAK") << "\n";
    return 0;
}
