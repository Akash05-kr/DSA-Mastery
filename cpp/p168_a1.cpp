#include <bits/stdc++.h>
using namespace std;

void solvePhone(int idx, const string& digits, string& curr, vector<string>& ans, const string mp[]) {
    if (idx == (int)digits.size()) {
        ans.push_back(curr);
        return;
    }
    int d = digits[idx] - '0';
    for (char ch : mp[d]) {
        curr.push_back(ch);
        solvePhone(idx + 1, digits, curr, ans, mp);
        curr.pop_back();
    }
}

vector<string> letterCombinations(const string& digits) {
    if (digits.empty()) return {};
    static const string mp[10] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    vector<string> ans;
    string curr;
    solvePhone(0, digits, curr, ans, mp);
    return ans;
}

int main() {
    for (const auto& s : letterCombinations("34")) cout << s << " ";
    cout << "\n";
    return 0;
}
