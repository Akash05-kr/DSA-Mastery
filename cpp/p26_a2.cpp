#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int maxDepth = 0;

int lomutoPartition(vector<int>& arr, int low, int high) {
    int pivot = arr[high];
    int i = low - 1;
    for (int j = low; j < high; j++)
        if (arr[j] <= pivot) swap(arr[++i], arr[j]);
    swap(arr[i + 1], arr[high]);
    return i + 1;
}

// Puts the median of arr[low], arr[mid], arr[high] at arr[high].
void medianToEnd(vector<int>& arr, int low, int high) {
    int mid = low + (high - low) / 2;
    if (arr[mid] < arr[low])  swap(arr[mid], arr[low]);  // now arr[low] <= arr[mid]
    // now arr[low] is the minimum of the three
    if (arr[high] < arr[low]) swap(arr[high], arr[low]);
    // arr[high] = smaller of mid/high = median
    if (arr[mid] < arr[high]) swap(arr[mid], arr[high]);
}

void quickSort(vector<int>& arr, int low, int high, int depth) {
    maxDepth = max(maxDepth, depth);
    if (low < high) {
        medianToEnd(arr, low, high);  // choose a good pivot first
        int p = lomutoPartition(arr, low, high);
        quickSort(arr, low, p - 1, depth + 1);
        quickSort(arr, p + 1, high, depth + 1);
    }
}

int main() {
    vector<vector<int>> tests = {{10, 7, 8, 9, 1, 5}, {1, 2, 3, 4, 5, 6, 7, 8}, {8, 7, 6, 5, 4, 3, 2, 1},
                                 {3, 3, 3, 3}, {}, {1}, {4, -2, 4, 0, -2}};
    for (auto a : tests) {
        string before = show(a);
        maxDepth = 0;
        quickSort(a, 0, (int)a.size() - 1, 1);
        cout << before << " -> " << show(a) << ", max depth = " << maxDepth << "\n";
    }
    mt19937 rng(2024);
    vector<int> big(100000);
    for (int& x : big) x = (int)(rng() % 1000000) - 500000;
    vector<int> expected = big;
    sort(expected.begin(), expected.end());
    quickSort(big, 0, (int)big.size() - 1, 1);
    cout << "large random array (100000 elements): " << (big == expected ? "matches std::sort" : "WRONG") << "\n";
    return 0;
}
