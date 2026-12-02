#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int comparisons = 0;  // only used for the demo output

void bubbleSortRecursive(vector<int>& arr, int n) {
    if (n <= 1) return;  // base case ('<=' also protects n = 0)
    for (int i = 0; i < n - 1; i++) {  // one pass over arr[0..n-1]
        comparisons++;
        if (arr[i] > arr[i + 1]) swap(arr[i], arr[i + 1]);
    }  // now arr[n-1] holds the maximum
    bubbleSortRecursive(arr, n - 1);  // sort the first n-1 elements
}

int main() {
    vector<vector<int>> tests = {{4, 3, 2, 1}, {1, 2, 3, 4}, {}, {5}, {2, 1, 2, 1}};
    for (auto a : tests) {
        string before = show(a);
        comparisons = 0;
        bubbleSortRecursive(a, (int)a.size());
        cout << before << " -> " << show(a) << ", comparisons = " << comparisons << "\n";
    }
    return 0;
}
