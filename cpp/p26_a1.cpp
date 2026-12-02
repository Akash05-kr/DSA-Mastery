#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int maxDepth = 0;  // deepest recursion level reached (demo only)

// Rearranges arr[low..high] around the pivot arr[high]; returns the pivot's final index.
int lomutoPartition(vector<int>& arr, int low, int high) {
    int pivot = arr[high];
    int i = low - 1;  // arr[low..i] holds elements <= pivot
    for (int j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            swap(arr[i], arr[j]);  // grow the "small" region
        }
    }
    swap(arr[i + 1], arr[high]);  // pivot goes right after the small region
    return i + 1;
}

void quickSort(vector<int>& arr, int low, int high, int depth) {
    maxDepth = max(maxDepth, depth);
    if (low < high) {
        int p = lomutoPartition(arr, low, high);  // arr[p] is now in its final place
        quickSort(arr, low, p - 1, depth + 1);  // left side
        quickSort(arr, p + 1, high, depth + 1);  // right side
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
