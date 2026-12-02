#include <bits/stdc++.h>
using namespace std;

int maxScore(const vector<int>& cardPoints, int k) {
    int n = (int)cardPoints.size();
    long long curSum = 0;
    for (int i = 0; i < k; i++) curSum += cardPoints[i];
    long long maxSum = curSum;
    for (int i = 0; i < k; i++) {
        curSum -= cardPoints[k - 1 - i];
        curSum += cardPoints[n - 1 - i];
        maxSum = max(maxSum, curSum);
    }
    return (int)maxSum;
}

int main() {
    cout << maxScore({1, 2, 3, 4, 5, 6}, 3) << "\n";
    cout << maxScore({5, 4, 1, 8, 7, 1, 3}, 3) << "\n";
    return 0;
}
