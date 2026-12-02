#include <bits/stdc++.h>
using namespace std;

double findMedianSortedArrays(const vector<int>& a, const vector<int>& b) {
    if (a.size() > b.size()) return findMedianSortedArrays(b, a);
    int n1 = (int)a.size(), n2 = (int)b.size();
    if (n1 + n2 == 0) return 0.0;
    int low = 0, high = n1;
    while (low <= high) {
        int cut1 = low + (high - low) / 2;
        int cut2 = (n1 + n2 + 1) / 2 - cut1;
        int l1 = (cut1 == 0) ? INT_MIN : a[cut1 - 1];
        int l2 = (cut2 == 0) ? INT_MIN : b[cut2 - 1];
        int r1 = (cut1 == n1) ? INT_MAX : a[cut1];
        int r2 = (cut2 == n2) ? INT_MAX : b[cut2];
        if (l1 <= r2 && l2 <= r1) {
            if ((n1 + n2) % 2 == 0)
                return ((double)max(l1, l2) + min(r1, r2)) / 2.0;
            return (double)max(l1, l2);
        }
        if (l1 > r2) high = cut1 - 1;
        else low = cut1 + 1;
    }
    return 0.0;
}

int main() {
    cout << findMedianSortedArrays({2, 4, 6}, {1, 3, 5}) << "\n";
    cout << findMedianSortedArrays({2, 4, 6}, {1, 3}) << "\n";
    cout << findMedianSortedArrays({}, {1}) << "\n";
    return 0;
}
