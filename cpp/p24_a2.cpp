#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int comparisons = 0;

void bubbleSortRecursiveOpt(vector<int>& arr, int n) {
    if (n <= 1) return;
    bool swapped = false;
    for (int i = 0; i < n - 1; i++) {
        comparisons++;
        if (arr[i] > arr[i + 1]) { swap(arr[i], arr[i + 1]); swapped = true; }
    }
    if (!swapped) return;  // already sorted: stop recursing
    bubbleSortRecursiveOpt(arr, n - 1);
}

int main() {
    vector<vector<int>> tests = {{4, 3, 2, 1}, {1, 2, 3, 4}, {}, {5}, {2, 1, 2, 1}};
    for (auto a : tests) {
        string before = show(a);
        comparisons = 0;
        bubbleSortRecursiveOpt(a, (int)a.size());
        cout << before << " -> " << show(a) << ", comparisons = " << comparisons << "\n";
    }
    return 0;
}
