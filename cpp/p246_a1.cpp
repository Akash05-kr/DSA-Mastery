#include <bits/stdc++.h>
using namespace std;

int leastIntervalHeap(const vector<char>& tasks, int n) {
    int freq[26] = {0};
    for (char t : tasks) freq[t - 'A']++;
    priority_queue<int> maxHeap;
    for (int f : freq) if (f > 0) maxHeap.push(f);
    int time = 0;
    while (!maxHeap.empty()) {
        vector<int> temp;
        int cycle = n + 1, used = 0;
        while (used < cycle && !maxHeap.empty()) {
            int cnt = maxHeap.top(); maxHeap.pop();
            if (cnt - 1 > 0) temp.push_back(cnt - 1);
            time++; used++;
        }
        for (int x : temp) maxHeap.push(x);
        if (maxHeap.empty()) break;
        time += (cycle - used); // Idle slots until next frame
    }
    return time;
}

int main() {
    cout << leastIntervalHeap({'A','A','A','B','B','B'}, 2) << "\n";
    cout << leastIntervalHeap({'A','C','A','B','D','B'}, 1) << "\n";
    return 0;
}
