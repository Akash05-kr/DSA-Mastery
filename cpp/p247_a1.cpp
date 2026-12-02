#include <bits/stdc++.h>
using namespace std;

bool isNStraightHand(const vector<int>& hand, int groupSize) {
    if (groupSize <= 0 || (int)hand.size() % groupSize != 0) return false;
    map<int, int> freq;
    for (int card : hand) freq[card]++;
    for (auto& [start, cnt] : freq) {
        int need = cnt;
        if (need == 0) continue;
        for (int i = 0; i < groupSize; i++) {
            auto it = freq.find(start + i);
            if (it == freq.end() || it->second < need) return false;
            it->second -= need;
        }
    }
    return true;
}

int main() {
    cout << boolalpha << isNStraightHand({1,2,3,6,2,3,4,7,8}, 3) << "\n";
    cout << boolalpha << isNStraightHand({1,2,3,4,5}, 4) << "\n";
    return 0;
}
