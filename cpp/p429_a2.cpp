#include <bits/stdc++.h>
using namespace std;

struct Node {
    Node* links[26] = {nullptr};

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    Node* get(char ch) const { return links[ch - 'a']; }
};

int countDistinctSubstrings(const string& s) {
    Node* root = new Node();
    int count = 1; // empty substring ""
    int n = s.size();
    for (int i = 0; i < n; i++) {
        Node* node = root;
        for (int j = i; j < n; j++) {
            if (!node->containsKey(s[j])) {
                node->put(s[j], new Node());
                count++;
            }
            node = node->get(s[j]);
        }
    }
    delete root;
    return count;
}

int main() {
    cout << countDistinctSubstrings("abab") << "\n";
    return 0;
}
