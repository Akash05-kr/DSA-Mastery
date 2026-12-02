#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> arr = {1, 2, 1, 3, 2};
    vector<int> queries = {1, 3, 4, 2, 10, 100};

    unordered_map<int, int> freq;
    for (int v : arr) freq[v]++;  // operator[] inserts 0 for a new key, then ++

    for (int q : queries) {
        auto it = freq.find(q);  // find() does NOT insert, unlike operator[]
        cout << q << " -> " << (it == freq.end() ? 0 : it->second) << "\n";
    }

    // unordered_map iteration order is unspecified, so print in first-occurrence order instead.
    cout << "Frequencies (first-occurrence order):\n";
    for (int v : arr) {
        auto it = freq.find(v);
        if (it == freq.end()) continue;  // already printed
        cout << v << " -> " << it->second << "\n";
        freq.erase(it);
    }
    return 0;
}
