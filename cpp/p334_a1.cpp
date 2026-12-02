#include <bits/stdc++.h>
using namespace std;

int wordLadderLength(const string& startWord, const string& targetWord, const vector<string>& wordList) {
    unordered_set<string> st(wordList.begin(), wordList.end());
    if (!st.count(targetWord)) return 0;
    queue<pair<string, int>> q;
    q.push({startWord, 1});
    st.erase(startWord);
    while (!q.empty()) {
        auto [word, steps] = q.front();
        q.pop();
        if (word == targetWord) return steps;
        for (int i = 0; i < (int)word.size(); i++) {
            char original = word[i];
            for (char ch = 'a'; ch <= 'z'; ch++) {
                word[i] = ch;
                if (st.count(word)) {
                    st.erase(word);
                    q.push({word, steps + 1});
                }
            }
            word[i] = original;
        }
    }
    return 0;
}

int main() {
    cout << wordLadderLength("der", "dfs", {"des","der","dfr","dgt","dfs"}) << "\n";
    cout << wordLadderLength("gedk", "geek", {"geek","gefk"}) << "\n";
    return 0;
}
