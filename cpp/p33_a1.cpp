#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void moveZerosExtra(vector<int>& arr) {
    vector<int> temp(arr.size(), 0);  // already filled with zeros
    int index = 0;
    for (int x : arr)
        if (x != 0) temp[index++] = x;  // non-zeros keep their order
    arr = temp;  // the tail of temp is zeros
}

int main() {
    vector<vector<int>> tests = {{0, 1, 0, 3, 12}, {}, {0}, {1, 2, 3}, {0, 0, 0}, {4, 0, 5, 0, 0, 6}, {0, -1, 0, 2}};
    for (auto a : tests) {
        string before = show(a);
        moveZerosExtra(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
