#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    string completeString(vector<string>& nums) {
        sort(nums.begin(), nums.end());
        string ans = "";
        for (const string& word : nums) {
            bool allPresent = true;
            for (int i = 1; i <= (int)word.size(); i++) {
                if (!binary_search(nums.begin(), nums.end(), word.substr(0, i))) {
                    allPresent = false;
                    break;
                }
            }
            if (allPresent) {
                if (word.size() > ans.size() || (word.size() == ans.size() && word < ans))
                    ans = word;
            }
        }
        return ans.empty() ? "None" : ans;
    }
};

int main() {
    vector<string> nums = {"n", "ni", "nin", "ninj", "ninja", "ninga"};
    Solution sol;
    cout << sol.completeString(nums) << "\n";
    return 0;
}
