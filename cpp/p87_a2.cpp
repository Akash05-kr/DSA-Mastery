#include <bits/stdc++.h>
using namespace std;

bool canPlace(const vector<int>& stalls, int cows, long long d) {
    int count = 1;
    int lastPos = stalls[0];
    for (size_t i = 1; i < stalls.size(); i++) {
        if ((long long)stalls[i] - lastPos >= d) {
            count++;
            lastPos = stalls[i];
            if (count >= cows) return true;
        }
    }
    return false;
}

long long aggressiveCows(vector<int> stalls, int cows) {
    if (cows <= 1 || (int)stalls.size() < cows) return 0;
    sort(stalls.begin(), stalls.end());
    long long low = 1;
    long long high = (long long)stalls.back() - stalls.front();
    long long ans = 0;
    while (low <= high) {
        long long mid = low + (high - low) / 2;
        if (canPlace(stalls, cows, mid)) {
            ans = mid;
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return ans;
}

int main() {
    cout << aggressiveCows({0, 3, 4, 7, 10, 9}, 4) << "\n";
    cout << aggressiveCows({4, 2, 1, 3, 6}, 2) << "\n";
    cout << aggressiveCows({1, 2}, 3) << "\n";
    return 0;
}
