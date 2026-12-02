#include <bits/stdc++.h>
using namespace std;

class LFUCache {
    struct Node {
        int key, val, cnt;
        Node *prev, *next;
        Node(int k, int v) : key(k), val(v), cnt(1), prev(nullptr), next(nullptr) {}
    };
    struct FreqList {
        int size = 0;
        Node *head, *tail;
        FreqList() {
            head = new Node(0, 0);
            tail = new Node(0, 0);
            head->next = tail;
            tail->prev = head;
        }
        ~FreqList() {
            for (Node* c = head; c != nullptr; ) { Node* nxt = c->next; delete c; c = nxt; }
        }
        void addFront(Node* node) {
            Node* nxt = head->next;
            node->next = nxt; node->prev = head;
            head->next = node; nxt->prev = node;
            size++;
        }
        void removeNode(Node* node) {
            node->prev->next = node->next;
            node->next->prev = node->prev;
            size--;
        }
    };
    int maxSize, curSize = 0, minFreq = 0;
    unordered_map<int, Node*> keyNode;
    unordered_map<int, FreqList*> freqMap;

    void touch(Node* node) {
        freqMap[node->cnt]->removeNode(node);
        if (node->cnt == minFreq && freqMap[node->cnt]->size == 0) minFreq++;
        node->cnt++;
        if (!freqMap.count(node->cnt)) freqMap[node->cnt] = new FreqList();
        freqMap[node->cnt]->addFront(node);
    }
public:
    LFUCache(int capacity) : maxSize(capacity) {}
    ~LFUCache() { for (auto& [f, lst] : freqMap) delete lst; }

    int get(int key) {
        auto it = keyNode.find(key);
        if (it == keyNode.end()) return -1;
        touch(it->second);
        return it->second->val;
    }
    void put(int key, int value) {
        if (maxSize <= 0) return;
        auto it = keyNode.find(key);
        if (it != keyNode.end()) {
            it->second->val = value;
            touch(it->second);
            return;
        }
        if (curSize == maxSize) {
            FreqList* lst = freqMap[minFreq];
            Node* evict = lst->tail->prev;
            keyNode.erase(evict->key);
            lst->removeNode(evict);
            delete evict;
            curSize--;
        }
        curSize++;
        minFreq = 1;
        Node* node = new Node(key, value);
        if (!freqMap.count(1)) freqMap[1] = new FreqList();
        freqMap[1]->addFront(node);
        keyNode[key] = node;
    }
};

int main() {
    LFUCache cache(2);
    cache.put(1, 1); cache.put(2, 2);
    cout << cache.get(1) << " ";
    cache.put(3, 3);
    cout << cache.get(2) << " " << cache.get(3) << " ";
    cache.put(4, 4);
    cout << cache.get(1) << " " << cache.get(3) << " " << cache.get(4) << "\n";
    return 0;
}
