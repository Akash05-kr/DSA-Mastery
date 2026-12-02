#include <bits/stdc++.h>
using namespace std;

int kthLargestMinHeap(const vector<int>& nums, int k) {
    priority_queue<int, vector<int>, greater<int>> pq;
    for (int x : nums) {
        pq.push(x);
        if ((int)pq.size() > k) pq.pop();
    }
    return pq.empty() ? -1 : pq.top();
}

int main() {
    cout << kthLargestMinHeap({3, 2, 1, 5, 6, 4}, 2) << "\n";
    cout << kthLargestMinHeap({-5, 4, 1, 2, -3}, 5) << "\n";
    return 0;
}
