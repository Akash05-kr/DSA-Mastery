#include <bits/stdc++.h>
using namespace std;

bool isPalRange(const string& s, int l, int r) {
    while (l < r) if (s[l++] != s[r--]) return false;
    return true;
}

void solvePartition(int idx, const string& s, vector<string>& path, vector<vector<string>>& ans) {
    if (idx == (int)s.size()) {
        ans.push_back(path);
        return;
    }
    for (int i = idx; i < (int)s.size(); i++) {
        if (isPalRange(s, idx, i)) {
            path.push_back(s.substr(idx, i - idx + 1));
            solvePartition(i + 1, s, path, ans);
            path.pop_back();
        }
    }
}

vector<vector<string>> partitionPalindrome(const string& s) {
    vector<vector<string>> ans;
    vector<string> path;
    solvePartition(0, s, path, ans);
    return ans;
}

int main() {
    for (const auto& part : partitionPalindrome("aab")) {
        cout << "["; for (size_t i = 0; i < part.size(); i++) cout << (i ? "," : "") << part[i]; cout << "]\n";
    }
    return 0;
}
