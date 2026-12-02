#include <bits/stdc++.h>
using namespace std;

int countPartitions(const vector<int>& a, long long maxSum) {
    int parts = 1;
    long long cur = 0;
    for (int x : a) {
        if (cur + x <= maxSum) cur += x;
        else { parts++; cur = x; }
    }
    return parts;
}

long long splitArray(const vector<int>& a, int k) {
    if (a.empty() || k <= 0 || k > (int)a.size()) return -1;
    long long low = *max_element(a.begin(), a.end());
    long long high = accumulate(a.begin(), a.end(), 0LL);
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (countPartitions(a, mid) > k) low = mid + 1;
        else high = mid - 1;
    }
    return low;
}

int main() {
    cout << splitArray({1, 2, 3, 4, 5}, 3) << "\n";
    cout << splitArray({3, 5, 1}, 3) << "\n";
    cout << splitArray({7, 2, 5, 10, 8}, 2) << "\n";
    return 0;
}
