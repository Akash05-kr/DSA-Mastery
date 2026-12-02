#include <bits/stdc++.h>
using namespace std;

double minimiseMaxDistanceHeap(const vector<int>& arr, int k) {
    int n = (int)arr.size();
    if (n <= 1) return 0.0;
    vector<int> howMany(n - 1, 0);
    priority_queue<pair<long double, int>> pq;
    for (int i = 0; i < n - 1; i++) {
        pq.push({(long double)(arr[i + 1] - arr[i]), i});
    }
    for (int gas = 0; gas < k; gas++) {
        auto top = pq.top();
        pq.pop();
        int idx = top.second;
        howMany[idx]++;
        long double iniDiff = (long double)(arr[idx + 1] - arr[idx]);
        long double newLen = iniDiff / (long double)(howMany[idx] + 1);
        pq.push({newLen, idx});
    }
    return (double)pq.top().first;
}

int main() {
    cout << fixed << setprecision(6);
    cout << minimiseMaxDistanceHeap({1, 2, 3, 4, 5}, 4) << "\n";
    cout << minimiseMaxDistanceHeap({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 1) << "\n";
    return 0;
}
