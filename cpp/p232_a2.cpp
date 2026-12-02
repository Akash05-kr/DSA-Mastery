#include <bits/stdc++.h>
using namespace std;

long long numberOfSubstrings(const string& s) {
    int n = (int)s.size();
    int freq[3] = {0};
    int left = 0;
    long long res = 0;
    for (int right = 0; right < n; right++) {
        freq[s[right] - 'a']++;
        while (freq[0] > 0 && freq[1] > 0 && freq[2] > 0) {
            res += (n - right);
            freq[s[left] - 'a']--;
            left++;
        }
    }
    return res;
}

int main() {
    cout << numberOfSubstrings("abcba") << "\n";
    cout << numberOfSubstrings("ccabcc") << "\n";
    return 0;
}
