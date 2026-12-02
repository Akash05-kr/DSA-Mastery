#include <bits/stdc++.h>
using namespace std;

int totalFruitMap(const vector<int>& fruits) {
    unordered_map<int, int> mp;
    int left = 0, best = 0;
    for (int right = 0; right < (int)fruits.size(); right++) {
        mp[fruits[right]]++;
        if (mp.size() > 2) {
            mp[fruits[left]]--;
            if (mp[fruits[left]] == 0) mp.erase(fruits[left]);
            left++;
        }
        best = max(best, right - left + 1);
    }
    return best;
}

int main() {
    cout << totalFruitMap({1, 2, 3, 2, 2}) << "\n";
    return 0;
}
