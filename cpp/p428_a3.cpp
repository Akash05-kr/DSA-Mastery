#include <bits/stdc++.h>
using namespace std;

struct Node {
    Node* links[26] = {nullptr};
    bool flag = false;

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    Node* get(char ch) const { return links[ch - 'a']; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    void setEnd() { flag = true; }
    bool isEnd() const { return flag; }
};

class Trie {
private:
    Node* root;
public:
    Trie() { root = new Node(); }
    ~Trie() { delete root; }

    void insert(const string& word) {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) node->put(ch, new Node());
            node = node->get(ch);
        }
        node->setEnd();
    }

    bool checkIfPrefixExists(const string& word) const {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) return false;
            node = node->get(ch);
            if (!node->isEnd()) return false;
        }
        return true;
    }
};

class Solution {
public:
    string completeString(vector<string>& nums) {
        Trie trie;
        for (const string& word : nums) trie.insert(word);
        string longest = "";
        for (const string& word : nums) {
            if (trie.checkIfPrefixExists(word)) {
                if (word.size() > longest.size() ||
                    (word.size() == longest.size() && word < longest)) {
                    longest = word;
                }
            }
        }
        return longest.empty() ? "None" : longest;
    }
};

int main() {
    vector<string> nums = {"n", "ni", "nin", "ninj", "ninja", "ninga"};
    Solution sol;
    cout << sol.completeString(nums) << "\n";
    return 0;
}
