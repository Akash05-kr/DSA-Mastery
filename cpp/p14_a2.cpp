#include <bits/stdc++.h>
using namespace std;

void printArr(const vector<int>& a) {
    cout << "[";
    for (size_t i = 0; i < a.size(); i++) cout << (i ? ", " : "") << a[i];
    cout << "]";
}

void reverseIter(vector<int>& arr) {
    int l = 0, r = (int)arr.size() - 1;
    while (l < r) {
        swap(arr[l++], arr[r--]);  // swap, then move both pointers inward
    }
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3, 4, 5}, {1, 2, 3, 4}, {7}, {}};
    for (auto arr : tests) {
        printArr(arr);
        reverseIter(arr);
        cout << " -> ";
        printArr(arr);
        cout << "\n";
    }
    return 0;
}
