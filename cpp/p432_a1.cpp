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

    int findMax(int num) const {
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
    vector<int> maximizeXor(vector<int>& arr, vector<vector<int>>& queries) {
        sort(arr.begin(), arr.end());
        vector<tuple<int, int, int>> offlineQueries;
        offlineQueries.reserve(queries.size());
        for (int idx = 0; idx < (int)queries.size(); idx++) {
            offlineQueries.emplace_back(queries[idx][1], queries[idx][0], idx);
        }
        sort(offlineQueries.begin(), offlineQueries.end());

        Trie trie;
        int n = arr.size(), i = 0;
        vector<int> ans(queries.size(), -1);
        for (const auto& [m, x, qIdx] : offlineQueries) {
            while (i < n && arr[i] <= m) {
                trie.insert(arr[i++]);
            }
            if (i != 0) ans[qIdx] = trie.findMax(x);
        }
        return ans;
    }
};

int main() {
    vector<int> arr = {0, 1, 2, 3, 4};
    vector<vector<int>> queries = {{3, 1}, {1, 3}, {5, 6}};
    Solution sol;
    vector<int> res = sol.maximizeXor(arr, queries);
    for (int i = 0; i < (int)res.size(); i++) {
        cout << res[i] << (i + 1 == (int)res.size() ? "" : " ");
    }
    cout << "\n";
    return 0;
}
