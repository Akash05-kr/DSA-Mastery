#include <bits/stdc++.h>
using namespace std;

void subsetSumRec(int idx, int curSum, const vector<int>& arr, vector<int>& sums) {
    if (idx == (int)arr.size()) {
        sums.push_back(curSum);
        return;
    }
    subsetSumRec(idx + 1, curSum + arr[idx], arr, sums);
    subsetSumRec(idx + 1, curSum, arr, sums);
}

vector<int> subsetSums(const vector<int>& arr) {
    vector<int> sums;
    sums.reserve(1 << (int)arr.size());
    subsetSumRec(0, 0, arr, sums);
    sort(sums.begin(), sums.end());
    return sums;
}

int main() {
    auto v1 = subsetSums({5, 2, 1});
    for (size_t i = 0; i < v1.size(); i++) cout << (i ? " " : "") << v1[i];
    cout << "\n";
    auto v2 = subsetSums({3, 1, 2});
    for (size_t i = 0; i < v2.size(); i++) cout << (i ? " " : "") << v2[i];
    cout << "\n";
    return 0;
}
