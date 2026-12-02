#include <bits/stdc++.h>
using namespace std;

class KthLargest {
    priority_queue<int, vector<int>, greater<int>> minHeap;
    int k;
public:
    KthLargest(int kVal, const vector<int>& nums) : k(kVal) {
        for (int x : nums) add(x);
    }
    int add(int val) {
        minHeap.push(val);
        if ((int)minHeap.size() > k) minHeap.pop();
        return minHeap.top();
    }
};

int main() {
    KthLargest kl(3, {1, 2, 3, 4});
    cout << kl.add(5) << " " << kl.add(2) << " " << kl.add(7) << "\n";
    return 0;
}
