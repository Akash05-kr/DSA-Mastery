#include <bits/stdc++.h>
using namespace std;

class MedianFinder {
    priority_queue<int> maxHeap; // Smaller (left) half
    priority_queue<int, vector<int>, greater<int>> minHeap; // Larger (right) half
public:
    void addNum(int num) {
        maxHeap.push(num);
        minHeap.push(maxHeap.top());
        maxHeap.pop();
        if (minHeap.size() > maxHeap.size()) {
            maxHeap.push(minHeap.top());
            minHeap.pop();
        }
    }
    double findMedian() const {
        if (maxHeap.size() == minHeap.size()) {
            return ((double)maxHeap.top() + minHeap.top()) / 2.0;
        }
        return (double)maxHeap.top();
    }
};

int main() {
    MedianFinder mf;
    mf.addNum(1); mf.addNum(6);
    cout << mf.findMedian() << " ";
    mf.addNum(3);
    cout << mf.findMedian() << "\n";
    return 0;
}
