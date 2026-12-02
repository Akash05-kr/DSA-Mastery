#include <bits/stdc++.h>
using namespace std;

int minCostBrute(vector<int> arr) {
    int total = 0;
    while (arr.size() > 1) {
        sort(arr.begin(), arr.end());
        int cost = arr[0] + arr[1];
        total += cost;
        arr.erase(arr.begin(), arr.begin() + 2);
        arr.push_back(cost);
    }
    return total;
}

int main() {
    cout << minCostBrute({4, 3, 2, 6}) << "\n";
    return 0;
}
