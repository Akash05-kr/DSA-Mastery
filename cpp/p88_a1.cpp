#include <bits/stdc++.h>
using namespace std;

int countStudents(const vector<int>& arr, long long maxPages) {
    int students = 1;
    long long cur = 0;
    for (int p : arr) {
        if (cur + p <= maxPages) cur += p;
        else { students++; cur = p; }
    }
    return students;
}

long long findPagesBrute(const vector<int>& arr, int m) {
    if (m <= 0 || m > (int)arr.size() || arr.empty()) return -1;
    long long lo = *max_element(arr.begin(), arr.end());
    long long hi = accumulate(arr.begin(), arr.end(), 0LL);
    for (long long pages = lo; pages <= hi; pages++) {
        if (countStudents(arr, pages) <= m) return pages;
    }
    return -1;
}

int main() {
    cout << findPagesBrute({12, 34, 67, 90}, 2) << "\n";
    cout << findPagesBrute({25, 46, 28, 49, 24}, 4) << "\n";
    cout << findPagesBrute({10, 20}, 3) << "\n";
    return 0;
}
