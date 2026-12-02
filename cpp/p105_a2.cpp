#include <bits/stdc++.h>
using namespace std;

bool isAnagram(const string& a, const string& b) {
    if (a.size() != b.size()) return false;
    int freq[256] = {0};
    for (unsigned char c : a) freq[c]++;
    for (unsigned char c : b) freq[c]--;
    for (int count : freq) if (count != 0) return false;
    return true;
}

int main() {
    cout << isAnagram("CAT", "ACT") << "\n";
    cout << isAnagram("rules", "lesrt") << "\n";
    return 0;
}
