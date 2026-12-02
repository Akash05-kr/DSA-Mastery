#include <bits/stdc++.h>
using namespace std;

int canPlace(const vector<int>& stalls, int cows, long long d) {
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

long long aggressiveCowsBrute(vector<int> stalls, int cows) {
    if (cows <= 1 || (int)stalls.size() < cows) return 0;
    sort(stalls.begin(), stalls.end());
    long long maxDist = (long long)stalls.back() - stalls.front();
    long long ans = 0;
    for (long long d = 1; d <= maxDist; d++) {
        if (canPlace(stalls, cows, d)) ans = d;
        else break;
    }
    return ans;
}

int main() {
    cout << aggressiveCowsBrute({0, 3, 4, 7, 10, 9}, 4) << "\n";
    cout << aggressiveCowsBrute({4, 2, 1, 3, 6}, 2) << "\n";
    cout << aggressiveCowsBrute({1, 2}, 3) << "\n";
    return 0;
}
