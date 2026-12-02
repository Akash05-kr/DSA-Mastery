#include <bits/stdc++.h>
using namespace std;

int totalFruit(const vector<int>& fruits) {
    int last = -1, secondLast = -1;
    int lastStreak = 0, cur = 0, best = 0;
    for (int f : fruits) {
        if (f == last || f == secondLast) cur++;
        else cur = lastStreak + 1;
        if (f == last) lastStreak++;
        else {
            lastStreak = 1;
            secondLast = last;
            last = f;
        }
        best = max(best, cur);
    }
    return best;
}

int main() {
    cout << totalFruit({1, 2, 1}) << "\n";
    cout << totalFruit({1, 2, 3, 2, 2}) << "\n";
    cout << totalFruit({1, 2, 1, 2, 3}) << "\n";
    return 0;
}
