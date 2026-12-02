#include <bits/stdc++.h>
using namespace std;

struct Node {
    Node* links[2] = {nullptr};
    ~Node() { delete links[0]; delete links[1]; }
    bool containsKey(int bit) const { return links[bit] != nullptr; }
    Node* get(int bit) const { return links[bit]; }
    void put(int bit, Node* node) { links[bit] = node; }
};

class Trie {
private:
    Node* root;
public:
    Trie() { root = new Node(); }
    ~Trie() { delete root; }

    void insert(int num) {
        Node* node = root;
        for (int i = 31; i >= 0; i--) {
            int bit = (static_cast<unsigned int>(num) >> i) & 1U;
            if (!node->containsKey(bit)) node->put(bit, new Node());
            node = node->get(bit);
        }
    }

    int getMax(int num) const {
        Node* node = root;
        unsigned int maxNum = 0;
        for (int i = 31; i >= 0; i--) {
            int bit = (static_cast<unsigned int>(num) >> i) & 1U;
            if (node->containsKey(1 - bit)) {
                maxNum |= (1U << i);
                node = node->get(1 - bit);
            } else {
                node = node->get(bit);
            }
        }
        return static_cast<int>(maxNum);
    }
};

class Solution {
public:
    int findMaximumXOR(vector<int>& nums) {
        if (nums.empty()) return 0;
        Trie trie;
        for (int num : nums) trie.insert(num);
        int maxi = 0;
        for (int num : nums) maxi = max(maxi, trie.getMax(num));
        return maxi;
    }
};

int main() {
    Solution obj;
    vector<int> nums = {3, 10, 5, 25, 2, 8};
    cout << obj.findMaximumXOR(nums) << "\n";
    return 0;
}
