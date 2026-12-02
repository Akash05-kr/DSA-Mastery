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

long long findPages(const vector<int>& arr, int m) {
    if (m <= 0 || m > (int)arr.size() || arr.empty()) return -1;
    long long low = *max_element(arr.begin(), arr.end());
    long long high = accumulate(arr.begin(), arr.end(), 0LL);
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (countStudents(arr, mid) > m) low = mid + 1;
        else high = mid - 1;
    }
    return low;
}

int main() {
    cout << findPages({12, 34, 67, 90}, 2) << "\n";
    cout << findPages({25, 46, 28, 49, 24}, 4) << "\n";
    cout << findPages({10, 20}, 3) << "\n";
    return 0;
}
