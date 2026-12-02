#include <bits/stdc++.h>
using namespace std;

long long minCostRopes(const vector<int>& arr) {
    if (arr.size() <= 1) return 0;
    priority_queue<long long, vector<long long>, greater<long long>> pq(arr.begin(), arr.end());
    long long res = 0;
    while (pq.size() > 1) {
        long long a = pq.top(); pq.pop();
        long long b = pq.top(); pq.pop();
        long long cost = a + b;
        res += cost;
        pq.push(cost);
    }
    return res;
}

int main() {
    cout << minCostRopes({4, 3, 2, 6}) << "\n";
    cout << minCostRopes({5}) << "\n";
    return 0;
}
