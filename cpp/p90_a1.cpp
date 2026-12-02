#include <bits/stdc++.h>
using namespace std;

int countPainters(const vector<int>& boards, long long limit) {
    int painters = 1;
    long long work = 0;
    for (int b : boards) {
        if (work + b <= limit) work += b;
        else { painters++; work = b; }
    }
    return painters;
}

long long painterPartition(const vector<int>& boards, int k) {
    if (boards.empty() || k <= 0) return -1;
    long long low = *max_element(boards.begin(), boards.end());
    long long high = accumulate(boards.begin(), boards.end(), 0LL);
    if (k >= (int)boards.size()) return low;
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (countPainters(boards, mid) > k) low = mid + 1;
        else high = mid - 1;
    }
    return low;
}

int main() {
    cout << painterPartition({5, 5, 5, 5}, 2) << "\n";
    cout << painterPartition({10, 20, 30, 40}, 2) << "\n";
    cout << painterPartition({10, 20, 30}, 5) << "\n";
    return 0;
}
