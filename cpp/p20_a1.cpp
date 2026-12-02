#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void selectionSort(vector<int>& arr) {
    int n = (int)arr.size();
    for (int i = 0; i < n - 1; i++) {  // the last element is automatically in place
        int minIndex = i;  // assume the first unsorted element is smallest
        for (int j = i + 1; j < n; j++)
            if (arr[j] < arr[minIndex]) minIndex = j;  // remember the smallest seen so far
        if (minIndex != i) swap(arr[i], arr[minIndex]); // place it at position i
    }
}

int main() {
    vector<vector<int>> tests = {{64, 25, 12, 22, 11}, {}, {1}, {3, 3, 3}, {5, 4, 3, 2, 1}, {1, 2, 3}};
    for (auto a : tests) {
        string before = show(a);
        selectionSort(a);
        cout << before << " -> " << show(a) << "\n";
    }

    // Stability demo: sort (number, tag) pairs by number only, using the same algorithm.
    vector<pair<int, char>> p = {{4, 'a'}, {4, 'b'}, {2, 'c'}};
    for (int i = 0; i < 2; i++) {
        int m = i;
        for (int j = i + 1; j < 3; j++) if (p[j].first < p[m].first) m = j;
        if (m != i) swap(p[i], p[m]);
    }
    cout << "Stability demo (sort by number only):";
    for (auto& x : p) cout << " " << x.first << x.second;
    cout << "\n";
    return 0;
}
