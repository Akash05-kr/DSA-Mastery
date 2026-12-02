#include <bits/stdc++.h>
using namespace std;

int totalFruitBrute(const vector<int>& fruits) {
    int n = (int)fruits.size(), best = 0;
    for (int i = 0; i < n; i++) {
        unordered_map<int, int> mp;
        for (int j = i; j < n; j++) {
            mp[fruits[j]]++;
            if (mp.size() > 2) break;
            best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    cout << totalFruitBrute({1, 2, 1}) << "\n";
    return 0;
}
