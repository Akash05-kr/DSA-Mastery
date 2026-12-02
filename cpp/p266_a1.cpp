#include <bits/stdc++.h>
using namespace std;

class LRUCachePage {
    struct Node {
        int key, val;
        Node *prev, *next;
        Node(int k, int v) : key(k), val(v), prev(nullptr), next(nullptr) {}
    };
    int cap;
    unordered_map<int, Node*> mp;
    Node *head, *tail;

    void addFront(Node* node) {
        Node* nxt = head->next;
        node->next = nxt; node->prev = head;
        head->next = node; nxt->prev = node;
    }
    void removeNode(Node* node) {
        node->prev->next = node->next;
        node->next->prev = node->prev;
    }
public:
    LRUCachePage(int capacity) : cap(capacity) {
        head = new Node(-1, -1);
        tail = new Node(-1, -1);
        head->next = tail; tail->prev = head;
    }
    ~LRUCachePage() {
        for (Node* c = head; c; ) { Node* nxt = c->next; delete c; c = nxt; }
    }
    int get(int key) {
        auto it = mp.find(key);
        if (it == mp.end()) return -1;
        Node* node = it->second;
        removeNode(node);
        addFront(node);
        return node->val;
    }
    void put(int key, int value) {
        if (cap <= 0) return;
        auto it = mp.find(key);
        if (it != mp.end()) {
            Node* node = it->second;
            node->val = value;
            removeNode(node);
            addFront(node);
            return;
        }
        if ((int)mp.size() == cap) {
            Node* lru = tail->prev;
            mp.erase(lru->key);
            removeNode(lru);
            delete lru;
        }
        Node* node = new Node(key, value);
        addFront(node);
        mp[key] = node;
    }
};

int main() {
    LRUCachePage cache(2);
    cache.put(1, 1); cache.put(2, 2);
    cout << cache.get(1) << " ";
    cache.put(3, 3);
    cout << cache.get(2) << " ";
    cache.put(4, 4);
    cout << cache.get(1) << " " << cache.get(3) << " " << cache.get(4) << "\n";
    return 0;
}
