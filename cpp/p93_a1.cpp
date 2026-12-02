#include <bits/stdc++.h>
using namespace std;

int kthElement(const vector<int>& a, const vector<int>& b, int k) {
    int m = (int)a.size(), n = (int)b.size();
    if (k <= 0 || k > m + n) return -1;
    if (m > n) return kthElement(b, a, k);
    int low = max(0, k - n);
    int high = min(k, m);
    while (low <= high) {
        int mid1 = low + (high - low) / 2;
        int mid2 = k - mid1;
        int l1 = (mid1 == 0) ? INT_MIN : a[mid1 - 1];
        int l2 = (mid2 == 0) ? INT_MIN : b[mid2 - 1];
        int r1 = (mid1 == m) ? INT_MAX : a[mid1];
        int r2 = (mid2 == n) ? INT_MAX : b[mid2];
        if (l1 <= r2 && l2 <= r1) return max(l1, l2);
        if (l1 > r2) high = mid1 - 1;
        else low = mid1 + 1;
    }
    return -1;
}

int main() {
    cout << kthElement({2, 3, 6, 7, 9}, {1, 4, 8, 10}, 5) << "\n";
    cout << kthElement({100, 112, 256, 349, 770}, {72, 86, 113, 119, 265, 445, 892}, 7) << "\n";
    return 0;
}
