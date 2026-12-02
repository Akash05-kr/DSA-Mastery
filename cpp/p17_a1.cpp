#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> arr = {1, 2, 1, 3, 2};
    vector<int> queries = {1, 3, 4, 2, 10, 100};
    for (int q : queries) {
        int count = 0;
        for (int x : arr)  // full scan for EVERY query
            if (x == q) count++;
        cout << q << " -> " << count << "\n";
    }
    return 0;
}
