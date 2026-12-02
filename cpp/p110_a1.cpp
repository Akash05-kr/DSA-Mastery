#include <bits/stdc++.h>
using namespace std;

long long atMostKDistinct(const string& s, int k) {
    if (k <= 0) return 0;
    int freq[256] = {0};
    int distinct = 0, left = 0;
    long long res = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        unsigned char rc = (unsigned char)s[right];
        if (freq[rc]++ == 0) distinct++;
        while (distinct > k) {
            unsigned char lc = (unsigned char)s[left++];
            if (--freq[lc] == 0) distinct--;
        }
        res += (right - left + 1);
    }
    return res;
}

long long countSubstringsExactK(const string& s, int k) {
    return atMostKDistinct(s, k) - atMostKDistinct(s, k - 1);
}

int main() {
    cout << countSubstringsExactK("pqpqs", 2) << "\n";
    cout << countSubstringsExactK("abcbaa", 3) << "\n";
    return 0;
}
