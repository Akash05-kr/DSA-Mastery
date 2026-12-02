#include <bits/stdc++.h>
using namespace std;

int findRangeXORBrute(int l, int r) {
    int ans = 0;
    for (int i = l; i <= r; i++) ans ^= i;
    return ans;
}

int main() {
    cout << findRangeXORBrute(3, 5) << "\n";
    cout << findRangeXORBrute(1, 3) << "\n";
    return 0;
}
