#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void rotateLeftByOneExtra(vector<int>& arr) {
    int n = (int)arr.size();
    if (n < 2) return;  // nothing to rotate (also avoids reading arr[0] of an empty array)
    vector<int> temp(n);
    for (int i = 1; i < n; i++) temp[i - 1] = arr[i];  // everyone moves one step left
    temp[n - 1] = arr[0];  // the first element goes last
    arr = temp;
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3, 4, 5}, {7}, {}, {1, 2}, {9, 8, 7}};
    for (auto a : tests) {
        string before = show(a);
        rotateLeftByOneExtra(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
