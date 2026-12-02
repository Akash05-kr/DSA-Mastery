#include <bits/stdc++.h>
using namespace std;

vector<vector<string>> findSequences(const string& beginWord, const string& endWord, const vector<string>& wordList) {
    unordered_set<string> st(wordList.begin(), wordList.end());
    vector<vector<string>> ans;
    if (!st.count(endWord)) return ans;
    queue<vector<string>> q;
    q.push({beginWord});
    vector<string> usedOnLevel = {beginWord};
    int level = 0;
    while (!q.empty()) {
        vector<string> vec = q.front();
        q.pop();
        if ((int)vec.size() > level) {
            level++;
            for (const string& w : usedOnLevel) st.erase(w);
            usedOnLevel.clear();
        }
        string word = vec.back();
        if (word == endWord) {
            if (ans.empty() || ans[0].size() == vec.size()) ans.push_back(vec);
            continue;
        }
        for (int i = 0; i < (int)word.size(); i++) {
            char original = word[i];
            for (char c = 'a'; c <= 'z'; c++) {
                word[i] = c;
                if (st.count(word)) {
                    vec.push_back(word);
                    q.push(vec);
                    usedOnLevel.push_back(word);
                    vec.pop_back();
                }
            }
            word[i] = original;
        }
    }
    return ans;
}

int main() {
    auto ans = findSequences("der", "dfs", {"des","der","dfr","dgt","dfs"});
    sort(ans.begin(), ans.end());
    for (const auto& seq : ans) {
        for (size_t i = 0; i < seq.size(); i++) cout << (i ? " " : "") << seq[i];
        cout << "\n";
    }
    return 0;
}
