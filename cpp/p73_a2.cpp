#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int firstOccurrence(const vector<int>& arr, int x) {
    int low = 0, high = (int)arr.size() - 1, first = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] == x) { first = mid; high = mid - 1; }  // keep looking left
        else if (arr[mid] < x) low = mid + 1;
        else high = mid - 1;
    }
    return first;
}

int lastOccurrence(const vector<int>& arr, int x) {
    int low = 0, high = (int)arr.size() - 1, last = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (arr[mid] == x) { last = mid; low = mid + 1; }  // keep looking right
        else if (arr[mid] < x) low = mid + 1;
        else high = mid - 1;
    }
    return last;
}

int countOccurrences(const vector<int>& arr, int x) {
    int first = firstOccurrence(arr, x);
    if (first == -1) return 0;  // x is not present
    return lastOccurrence(arr, x) - first + 1;
}

int main() {
    vector<int> base = {2, 2, 3, 3, 3, 3, 4};
    vector<pair<vector<int>, int>> tests = {{base, 3}, {base, 2}, {base, 4}, {base, 5}, {base, 1}, {{}, 5}, {{7, 7, 7}, 7}, {{1, 2, 3}, 2}};
    for (const auto& [a, x] : tests) cout << show(a) << ", x = " << x << " -> " << countOccurrences(a, x) << "\n";
    mt19937 rng(9);  // randomised cross-check against std::count
    bool ok = true;
    for (int trial = 0; trial < 3000 && ok; trial++) {
        vector<int> a(rng() % 14);
        for (int& v : a) v = (int)(rng() % 6);
        sort(a.begin(), a.end());
        int x = (int)(rng() % 8) - 1;
        if (countOccurrences(a, x) != (int)count(a.begin(), a.end(), x)) ok = false;
    }
    cout << "random cross-check vs std::count (3000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    return 0;
}
