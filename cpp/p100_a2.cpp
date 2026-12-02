#include <bits/stdc++.h>
using namespace std;

string reverseWords(const string& s) {
    string res;
    int i = (int)s.size() - 1;
    while (i >= 0) {
        while (i >= 0 && s[i] == ' ') i--;
        if (i < 0) break;
        int end = i;
        while (i >= 0 && s[i] != ' ') i--;
        if (!res.empty()) res += ' ';
        res.append(s, i + 1, end - i);
    }
    return res;
}

int main() {
    cout << "[" << reverseWords("welcome to the jungle") << "]\n";
    cout << "[" << reverseWords("  amazing   coding skills  ") << "]\n";
    return 0;
}
