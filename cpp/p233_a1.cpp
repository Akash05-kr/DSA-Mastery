#include <bits/stdc++.h>
using namespace std;

int maxScoreBrute(const vector<int>& cardPoints, int k) {
    int n = (int)cardPoints.size(), best = 0;
    for (int i = 0; i <= k; i++) {
        int cur = 0;
        for (int j = 0; j < i; j++) cur += cardPoints[j];
        for (int j = 0; j < k - i; j++) cur += cardPoints[n - 1 - j];
        best = max(best, cur);
    }
    return best;
}

int main() {
    cout << maxScoreBrute({1, 2, 3, 4, 5, 6}, 3) << "\n";
    return 0;
}
