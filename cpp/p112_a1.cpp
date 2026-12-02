#include <bits/stdc++.h>
using namespace std;

int beautySum(const string& s) {
    int n = (int)s.size(), ans = 0;
    for (int i = 0; i < n; i++) {
        int freq[26] = {0};
        for (int j = i; j < n; j++) {
            freq[s[j] - 'a']++;
            int maxi = 0, mini = INT_MAX;
            for (int k = 0; k < 26; k++) {
                if (freq[k] > 0) {
                    maxi = max(maxi, freq[k]);
                    mini = min(mini, freq[k]);
                }
            }
            ans += (maxi - mini);
        }
    }
    return ans;
}

int main() {
    cout << beautySum("xyx") << "\n";
    cout << beautySum("aabcbaa") << "\n";
    return 0;
}
