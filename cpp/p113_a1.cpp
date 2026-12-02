#include <bits/stdc++.h>
using namespace std;

string reverseWordsCopy(const string& s) {
    vector<string> words;
    int n = (int)s.size(), i = 0;
    while (i < n) {
        while (i < n && s[i] == ' ') i++;
        if (i >= n) break;
        int start = i;
        while (i < n && s[i] != ' ') i++;
        words.push_back(s.substr(start, i - start));
    }
    reverse(words.begin(), words.end());
    string ans;
    for (size_t k = 0; k < words.size(); k++) {
        if (k) ans += ' ';
        ans += words[k];
    }
    return ans;
}

int main() {
    cout << "[" << reverseWordsCopy(" amazing coding skills ") << "]\n";
    return 0;
}
