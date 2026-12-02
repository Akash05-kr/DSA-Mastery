#include <bits/stdc++.h>
using namespace std;

void freqHash(const vector<int>& a) {
    unordered_map<int, int> freq;
    for (int x : a) freq[x]++;  // pass 1: count everything in O(N)
    for (int x : a) {  // pass 2: report in first-occurrence order
        auto it = freq.find(x);
        if (it == freq.end()) continue;  // already reported
        cout << x << " -> " << it->second << "\n";
        freq.erase(it);  // so duplicates are not printed again
    }
}

int main() {
    vector<vector<int>> tests = {{10, 5, 10, 15, 10, 5}, {-1, 1000000000, -1}};
    for (size_t t = 0; t < tests.size(); t++) {
        cout << "Array " << t + 1 << ":\n";
        freqHash(tests[t]);
    }
    return 0;
}
