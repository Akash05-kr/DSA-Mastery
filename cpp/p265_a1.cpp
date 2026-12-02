#include <bits/stdc++.h>
using namespace std;

double averageWaitingTimeSJF(vector<int> jobs) {
    if (jobs.empty()) return 0.0;
    sort(jobs.begin(), jobs.end());
    long long waitSum = 0, elapsed = 0;
    for (int dur : jobs) {
        waitSum += elapsed;
        elapsed += dur;
    }
    return (double)waitSum / jobs.size();
}

int main() {
    cout << averageWaitingTimeSJF({3, 1, 4, 2, 5}) << "\n";
    cout << averageWaitingTimeSJF({4, 3, 7, 1, 2}) << "\n";
    return 0;
}
