#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void insertionSortForward(vector<int>& arr, int i, int n) {
    if (i >= n) return;  // all elements inserted
    int key = arr[i];  // arr[0..i-1] is already sorted
    int j = i - 1;
    while (j >= 0 && arr[j] > key) { arr[j + 1] = arr[j]; j--; }
    arr[j + 1] = key;
    insertionSortForward(arr, i + 1, n);  // continue with the next element
}

int main() {
    vector<vector<int>> tests = {{5, 3, 4, 1}, {1, 2, 3}, {}, {7}, {3, 1, 3, 2}};
    for (auto a : tests) {
        string before = show(a);
        insertionSortForward(a, 1, (int)a.size());
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
