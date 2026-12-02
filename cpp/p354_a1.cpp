#include <bits/stdc++.h>
using namespace std;

int minimumMultiplications(const vector<int>& arr, int start, int end) {
    if (start == end) return 0;
    const int MOD = 100000;
    vector<int> dist(MOD, 1e9);
    queue<pair<int, int>> q;
    dist[start] = 0;
    q.push({start, 0});
    while (!q.empty()) {
        auto [node, steps] = q.front();
        q.pop();
        for (int x : arr) {
            int num = (int)((1LL * node * x) % MOD);
            if (steps + 1 < dist[num]) {
                dist[num] = steps + 1;
                if (num == end) return steps + 1;
                q.push({num, steps + 1});
            }
        }
    }
    return -1;
}

int main() {
    cout << minimumMultiplications({2, 5, 7}, 3, 30) << "\n";
    cout << minimumMultiplications({3, 4, 65}, 7, 66175) << "\n";
    return 0;
}
