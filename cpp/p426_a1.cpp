#include <bits/stdc++.h>
using namespace std;

struct Node {
    Node* links[26] = {nullptr};
    bool flag = false;

    ~Node() {
        for (int i = 0; i < 26; i++) delete links[i];
    }

    bool containsKey(char ch) const { return links[ch - 'a'] != nullptr; }
    void put(char ch, Node* node) { links[ch - 'a'] = node; }
    Node* get(char ch) const { return links[ch - 'a']; }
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

    bool search(const string& word) const {
        Node* node = root;
        for (char ch : word) {
            if (!node->containsKey(ch)) return false;
            node = node->get(ch);
        }
        return node->isEnd();
    }

    bool startsWith(const string& prefix) const {
        Node* node = root;
        for (char ch : prefix) {
            if (!node->containsKey(ch)) return false;
            node = node->get(ch);
        }
        return true;
    }
};

int main() {
    Trie* obj = new Trie();
    obj->insert("striver");
    obj->insert("striving");
    cout << boolalpha;
    cout << obj->search("striver") << "\n";
    cout << obj->search("striv") << "\n";
    cout << obj->startsWith("striv") << "\n";
    cout << obj->startsWith("stri") << "\n";
    delete obj;
    return 0;
}
