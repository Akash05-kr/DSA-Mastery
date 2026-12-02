#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void rotateLeftByOne(vector<int>& arr) {
    int n = (int)arr.size();
    if (n < 2) return;
    int first = arr[0];  // the only value that would be overwritten and lost
    for (int i = 0; i < n - 1; i++)
        // shift left, front to back (each slot is read before it is overwritten)
        arr[i] = arr[i + 1];
    arr[n - 1] = first;  // the old first element becomes the last
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3, 4, 5}, {7}, {}, {1, 2}, {9, 8, 7}};
    for (auto a : tests) {
        string before = show(a);
        rotateLeftByOne(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
