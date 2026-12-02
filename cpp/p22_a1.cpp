#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void insertionSort(vector<int>& arr) {
    int n = (int)arr.size();
    for (int i = 1; i < n; i++) {  // arr[0..i-1] is already sorted
        int key = arr[i];  // element to insert
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {  // strict '>' keeps the sort stable
            arr[j + 1] = arr[j];  // shift the larger element one step right
            j--;
        }
        arr[j + 1] = key;  // drop the key into the gap
    }
}

int main() {
    vector<vector<int>> tests = {{8, 3, 5, 2}, {1, 2, 3, 4}, {4, 3, 2, 1}, {}, {2, 2, 1}, {9}};
    for (auto a : tests) {
        string before = show(a);
        insertionSort(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
