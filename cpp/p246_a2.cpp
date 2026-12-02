#include <bits/stdc++.h>
using namespace std;

int leastIntervalMath(const vector<char>& tasks, int n) {
    int freq[26] = {0}, maxFreq = 0, maxCount = 0;
    for (char t : tasks) maxFreq = max(maxFreq, ++freq[t - 'A']);
    for (int f : freq) if (f == maxFreq) maxCount++;
    int frameSlots = (maxFreq - 1) * (n + 1) + maxCount;
    return max((int)tasks.size(), frameSlots);
}

int main() {
    cout << leastIntervalMath({'A','A','A','B','B','B'}, 2) << "\n";
    cout << leastIntervalMath({'A','C','A','B','D','B'}, 1) << "\n";
    cout << leastIntervalMath({'A','A','A','B','B','B'}, 0) << "\n";
    return 0;
}
