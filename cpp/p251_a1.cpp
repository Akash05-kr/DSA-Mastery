#include <bits/stdc++.h>
using namespace std;

vector<int> maxCombBrute(const vector<int>& a, const vector<int>& b, int k) {
    vector<int> sums;
    for (int x : a) for (int y : b) sums.push_back(x + y);
    sort(sums.begin(), sums.end(), greater<int>());
    sums.resize(min((int)sums.size(), k));
    return sums;
}

int main() {
    auto r = maxCombBrute({7, 3}, {1, 6}, 2);
    cout << r[0] << " " << r[1] << "\n";
    return 0;
}
