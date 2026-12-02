#include <bits/stdc++.h>
using namespace std;

string reverseWordsInPlace(string s) {
    int n = (int)s.size();
    reverse(s.begin(), s.end());
    int write = 0, read = 0;
    while (read < n) {
        while (read < n && s[read] == ' ') read++;
        if (read >= n) break;
        if (write > 0) s[write++] = ' ';
        int wordStart = write;
        while (read < n && s[read] != ' ') s[write++] = s[read++];
        reverse(s.begin() + wordStart, s.begin() + write);
    }
    s.resize(write);
    return s;
}

int main() {
    cout << "[" << reverseWordsInPlace(" amazing coding skills ") << "]\n";
    cout << "[" << reverseWordsInPlace("   ") << "]\n";
    return 0;
}
