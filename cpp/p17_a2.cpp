#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MAXV = 13;  // assumes every value lies in [0, 12]
    vector<int> arr = {1, 2, 1, 3, 2};
    vector<int> queries = {1, 3, 4, 2, 10, 100};

    vector<int> hashArr(MAXV, 0);  // hashArr[v] = how many times v occurs
    for (int v : arr) hashArr[v]++;  // pre-compute in O(N)

    for (int q : queries) {
        // guard against out-of-range queries
        int answer = (q >= 0 && q < MAXV) ? hashArr[q] : 0;
        cout << q << " -> " << answer << "\n";
    }
    return 0;
}
