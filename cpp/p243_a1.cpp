#include <bits/stdc++.h>
using namespace std;

vector<int> sortKSortedBrute(vector<int> arr) {
    sort(arr.begin(), arr.end());
    return arr;
}

int main() {
    auto r = sortKSortedBrute({6, 5, 3, 2, 8, 10, 9});
    for (size_t i = 0; i < r.size(); i++) cout << (i ? " " : "") << r[i];
    cout << "\n";
    return 0;
}
