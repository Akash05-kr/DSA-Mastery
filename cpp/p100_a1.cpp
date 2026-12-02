#include <bits/stdc++.h>
using namespace std;

string reverseWordsBrute(const string& s) {
    vector<string> words;
    string word;
    for (char ch : s) {
        if (ch != ' ') word += ch;
        else if (!word.empty()) { words.push_back(word); word.clear(); }
    }
    if (!word.empty()) words.push_back(word);
    reverse(words.begin(), words.end());
    string res;
    for (size_t i = 0; i < words.size(); i++) {
        if (i) res += ' ';
        res += words[i];
    }
    return res;
}

int main() {
    cout << "[" << reverseWordsBrute("welcome to the jungle") << "]\n";
    cout << "[" << reverseWordsBrute("  amazing   coding skills  ") << "]\n";
    return 0;
}
