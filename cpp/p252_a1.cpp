#include <bits/stdc++.h>
using namespace std;

class MedianFinderBrute {
    vector<int> nums;
public:
    void addNum(int num) { nums.push_back(num); }
    double findMedian() {
        sort(nums.begin(), nums.end());
        int n = (int)nums.size();
        if (n % 2 == 1) return nums[n / 2];
        return ((double)nums[n / 2 - 1] + nums[n / 2]) / 2.0;
    }
};

int main() {
    MedianFinderBrute mf;
    mf.addNum(1); mf.addNum(2); mf.addNum(3);
    cout << mf.findMedian() << "\n";
    return 0;
}
