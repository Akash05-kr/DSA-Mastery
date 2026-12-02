#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

// Merge the sorted ranges arr[l..mid] and arr[mid+1..r].
// (Named mergeHalves to avoid confusion with std::merge.)
void mergeHalves(vector<int>& arr, int l, int mid, int r) {
    vector<int> temp;  // collects the merged result
    int i = l, j = mid + 1;  // fronts of the left and right halves
    while (i <= mid && j <= r) {
        if (arr[i] <= arr[j]) temp.push_back(arr[i++]);  // '<=' takes left on ties: stable
        else                  temp.push_back(arr[j++]);
    }
    while (i <= mid) temp.push_back(arr[i++]); // leftovers of the left half
    while (j <= r)   temp.push_back(arr[j++]); // leftovers of the right half
    for (int k = l; k <= r; k++) arr[k] = temp[k - l];  // copy back
}

void mergeSort(vector<int>& arr, int l, int r) {
    if (l >= r) return;  // base case: at most one element
    int mid = l + (r - l) / 2;  // avoids overflow of (l + r)
    mergeSort(arr, l, mid);  // sort left half
    mergeSort(arr, mid + 1, r);  // sort right half
    mergeHalves(arr, l, mid, r);  // combine
}

int main() {
    vector<vector<int>> tests = {{5, 2, 4, 6, 1, 3}, {}, {1}, {3, 1, 2}, {1, 2, 3, 4, 5},
                                 {5, 4, 3, 2, 1}, {4, -2, 4, 0, -2}, {2, 2, 2}};
    for (auto a : tests) {
        string before = show(a);
        mergeSort(a, 0, (int)a.size() - 1);
        cout << before << " -> " << show(a) << "\n";
    }
    mt19937 rng(12345);
    vector<int> big(100000);
    for (int& x : big) x = (int)(rng() % 1000000) - 500000;
    vector<int> expected = big;
    sort(expected.begin(), expected.end());
    mergeSort(big, 0, (int)big.size() - 1);
    cout << "large random array (100000 elements): " << (big == expected ? "matches std::sort" : "WRONG") << "\n";
    return 0;
}
