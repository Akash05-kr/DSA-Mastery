#include <bits/stdc++.h>
using namespace std;

int characterReplacementBrute(const string& s, int k) {
    int n = (int)s.size(), best = 0;
    for (int i = 0; i < n; i++) {
        int freq[26] = {0}, maxF = 0;
        for (int j = i; j < n; j++) {
            maxF = max(maxF, ++freq[s[j] - 'A']);
            if ((j - i + 1) - maxF <= k) best = max(best, j - i + 1);
        }
    }
    return best;
}

int main() {
    cout << characterReplacementBrute("AABABBA", 1) << "\n";
    return 0;
}
