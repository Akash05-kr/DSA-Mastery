#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int bubbleSortBasic(vector<int>& arr) {  // returns the number of comparisons made
    int n = (int)arr.size(), comparisons = 0;
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {  // the last i elements are already final
            comparisons++;
            if (arr[j] > arr[j + 1]) swap(arr[j], arr[j + 1]);
        }
    }
    return comparisons;
}

int main() {
    vector<vector<int>> tests = {{5, 1, 4, 2, 8}, {1, 2, 3, 4, 5}, {5, 4, 3, 2, 1}, {}, {2, 2, 1}};
    for (auto a : tests) {
        string before = show(a);
        int c = bubbleSortBasic(a);
        cout << before << " -> " << show(a) << ", comparisons = " << c << "\n";
    }
    return 0;
}
