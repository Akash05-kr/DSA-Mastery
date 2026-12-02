#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void sortDutchFlag(vector<int>& arr) {
    int low = 0, mid = 0, high = (int)arr.size() - 1;
    // [0, low) = 0s   [low, mid) = 1s   [mid, high] = unknown   (high, n) = 2s
    while (mid <= high) {
        if (arr[mid] == 0) {
            swap(arr[low], arr[mid]);  // move the 0 to the zero region
            low++;
            mid++;  // arr[low] was a 1 (or mid itself), so mid can advance
        } else if (arr[mid] == 1) {
            mid++;  // a 1 is already in the right zone
        } else {
            swap(arr[mid], arr[high]);  // send the 2 to the end
            high--;  // do NOT advance mid: the swapped-in element is unknown
        }
    }
}

int main() {
    vector<vector<int>> tests = {{0, 2, 1, 2, 0, 1}, {}, {1}, {2, 2, 2}, {2, 1, 0}, {0, 0, 1, 1, 2, 2}, {1, 0, 2, 1, 0, 2, 0}};
    for (auto a : tests) {
        string before = show(a);
        sortDutchFlag(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
