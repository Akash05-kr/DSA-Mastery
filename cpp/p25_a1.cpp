#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void insertionSortRecursive(vector<int>& arr, int n) {
    if (n <= 1) return;  // base: 0 or 1 element is sorted
    insertionSortRecursive(arr, n - 1);  // arr[0..n-2] becomes sorted first
    int last = arr[n - 1];  // element to insert (work AFTER the call)
    int j = n - 2;
    while (j >= 0 && arr[j] > last) {  // shift larger elements right
        arr[j + 1] = arr[j];
        j--;
    }
    arr[j + 1] = last;  // drop it into the gap
}

int main() {
    vector<vector<int>> tests = {{5, 3, 4, 1}, {1, 2, 3}, {}, {7}, {3, 1, 3, 2}};
    for (auto a : tests) {
        string before = show(a);
        insertionSortRecursive(a, (int)a.size());
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
