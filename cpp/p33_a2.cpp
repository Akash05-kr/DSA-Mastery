#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void moveZeros(vector<int>& arr) {
    int n = (int)arr.size();
    int j = -1;  // index of the first zero
    for (int i = 0; i < n; i++)
        if (arr[i] == 0) { j = i; break; }
    if (j == -1) return;  // no zeros: nothing to do
    for (int i = j + 1; i < n; i++) {
        if (arr[i] != 0) {
            swap(arr[i], arr[j]);  // bring the non-zero in front of the zero block
            j++;  // the first zero moved one step right
        }
    }
}

int main() {
    vector<vector<int>> tests = {{0, 1, 0, 3, 12}, {}, {0}, {1, 2, 3}, {0, 0, 0}, {4, 0, 5, 0, 0, 6}, {0, -1, 0, 2}};
    for (auto a : tests) {
        string before = show(a);
        moveZeros(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
