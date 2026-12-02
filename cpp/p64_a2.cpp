#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

long long mergeAndCount(vector<int>& arr, int low, int mid, int high) {
    vector<int> temp;
    int i = low, j = mid + 1;
    long long cnt = 0;
    while (i <= mid && j <= high) {
        if (arr[i] <= arr[j]) {
            temp.push_back(arr[i++]);
        } else {
            temp.push_back(arr[j++]);
            cnt += (mid - i + 1);  // arr[i..mid] are all > arr[j]: that many inversions at once
        }
    }
    while (i <= mid) temp.push_back(arr[i++]);
    while (j <= high) temp.push_back(arr[j++]);
    for (int k = low; k <= high; k++) arr[k] = temp[k - low];
    return cnt;
}

long long mergeSortCount(vector<int>& arr, int low, int high) {
    if (low >= high) return 0;
    int mid = low + (high - low) / 2;
    long long cnt = mergeSortCount(arr, low, mid);  // inversions inside the left half
    cnt += mergeSortCount(arr, mid + 1, high);  // inversions inside the right half
    cnt += mergeAndCount(arr, low, mid, high);  // inversions between the halves
    return cnt;
}

// by value: the merge sort would otherwise sort the caller's array
long long inversionsMerge(vector<int> a) {
    return mergeSortCount(a, 0, (int)a.size() - 1);
}

long long inversionsBrute(const vector<int>& a) {  // reference for the cross-check
    long long cnt = 0;
    for (size_t i = 0; i < a.size(); i++)
        for (size_t j = i + 1; j < a.size(); j++)
            if (a[i] > a[j]) cnt++;
    return cnt;
}

int main() {
    vector<vector<int>> tests = {{5, 4, 3, 2, 1}, {1, 2, 3}, {}, {2, 4, 1, 3, 5}, {1, 1, 1}, {3, -1, 2, -5}, {7}, {2, 1, 2, 1}};
    for (const auto& a : tests) cout << show(a) << " -> " << inversionsMerge(a) << "\n";
    mt19937 rng(51);
    bool ok = true;
    for (int t = 0; t < 2000 && ok; t++) {
        vector<int> a(rng() % 16);
        for (int& x : a) x = (int)(rng() % 9) - 4;
        if (inversionsMerge(a) != inversionsBrute(a)) ok = false;
    }
    cout << "random cross-check (2000 arrays): " << (ok ? "all agree" : "MISMATCH") << "\n";
    int n = 100000;  // reversed array: N(N-1)/2 inversions, more than INT_MAX
    vector<int> rev(n);
    for (int i = 0; i < n; i++) rev[i] = n - i;
    cout << "reversed array of 100000 elements -> " << inversionsMerge(rev) << "\n";
    return 0;
}
