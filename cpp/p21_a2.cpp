#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int bubbleSort(vector<int>& arr) {  // returns the number of comparisons made
    int n = (int)arr.size(), comparisons = 0;
    for (int i = 0; i < n - 1; i++) {
        bool swapped = false;  // did this pass change anything?
        for (int j = 0; j < n - i - 1; j++) {
            comparisons++;
            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) break;  // no swaps: already sorted, stop early
    }
    return comparisons;
}

int main() {
    vector<vector<int>> tests = {{5, 1, 4, 2, 8}, {1, 2, 3, 4, 5}, {5, 4, 3, 2, 1}, {}, {2, 2, 1}};
    for (auto a : tests) {
        string before = show(a);
        int c = bubbleSort(a);
        cout << before << " -> " << show(a) << ", comparisons = " << c << "\n";
    }
    return 0;
}
