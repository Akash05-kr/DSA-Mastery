#include <bits/stdc++.h>
using namespace std;

void printArr(const vector<int>& a) {
    cout << "[";
    for (size_t i = 0; i < a.size(); i++) cout << (i ? ", " : "") << a[i];
    cout << "]";
}

void reverseArray(vector<int>& arr, int l, int r) {
    if (l >= r) return;  // base: pointers met or crossed
    swap(arr[l], arr[r]);  // fix the outermost pair
    reverseArray(arr, l + 1, r - 1);  // solve the inner sub-array
}

int main() {
    vector<vector<int>> tests = {{1, 2, 3, 4, 5}, {1, 2, 3, 4}, {7}, {}};
    for (auto arr : tests) {
        printArr(arr);
        reverseArray(arr, 0, (int)arr.size() - 1);  // explicit cast: size() is unsigned
        cout << " -> ";
        printArr(arr);
        cout << "\n";
    }
    return 0;
}
