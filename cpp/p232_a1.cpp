#include <bits/stdc++.h>
using namespace std;

int numSubstringsBrute(const string& s) {
    int n = (int)s.size(), cnt = 0;
    for (int i = 0; i < n; i++) {
        int freq[3] = {0};
        for (int j = i; j < n; j++) {
            freq[s[j] - 'a']++;
            if (freq[0] > 0 && freq[1] > 0 && freq[2] > 0) cnt++;
        }
    }
    return cnt;
}

int main() {
    cout << numSubstringsBrute("abcba") << "\n";
    return 0;
}
