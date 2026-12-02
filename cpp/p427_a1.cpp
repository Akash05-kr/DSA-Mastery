#include <bits/stdc++.h>
using namespace std;

struct Node {
    Node* links[26] = {nullptr};
    int cntEndWith = 0;
    int cntPrefix = 0;

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    Node* get(char ch) const { return links[ch - 'a']; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    void increaseEnd() { cntEndWith++; }
    void increasePrefix() { cntPrefix++; }
    void deleteEnd() { cntEndWith--; }
    void reducePrefix() { cntPrefix--; }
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
            node->increasePrefix();
        }
        node->increaseEnd();
    }

    int countWordsEqualTo(const string& word) const {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) return 0;
            node = node->get(ch);
        }
        return node->cntEndWith;
    }

    int countWordsStartingWith(const string& prefix) const {
        Node* node = root;
        for (char ch : prefix) {
            if (!node->containsKey(ch)) return 0;
            node = node->get(ch);
        }
        return node->cntPrefix;
    }

    void erase(const string& word) {
        if (countWordsEqualTo(word) == 0) return;
        Node* node = root;
        for (char ch : word) {
            node = node->get(ch);
            node->reducePrefix();
        }
        node->deleteEnd();
    }
};

int main() {
    Trie trie;
    trie.insert("apple");
    trie.insert("apple");
    cout << trie.countWordsEqualTo("apple") << "\n";
    cout << trie.countWordsStartingWith("app") << "\n";
    trie.erase("apple");
    cout << trie.countWordsEqualTo("apple") << "\n";
    cout << trie.countWordsStartingWith("app") << "\n";
    return 0;
}
