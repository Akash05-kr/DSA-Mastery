#include <bits/stdc++.h>
using namespace std;

int kDistinctBrute(const string& s, int k) {
    int n = (int)s.size(), best = 0;
    for (int i = 0; i < n; i++) {
        unordered_map<char, int> freq;
        for (int j = i; j < n; j++) {
            freq[s[j]]++;
            if ((int)freq.size() > k) break;
            best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    cout << kDistinctBrute("aababbcaacc", 2) << "\n";
    return 0;
}
