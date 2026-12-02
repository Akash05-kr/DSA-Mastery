#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void sortByCounting(vector<int>& arr) {  // values must be 0, 1 or 2
    int cnt0 = 0, cnt1 = 0, cnt2 = 0;
    for (int x : arr) {
        if (x == 0) cnt0++;
        else if (x == 1) cnt1++;
        else cnt2++;
    }
    int n = (int)arr.size();
    for (int i = 0; i < cnt0; i++) arr[i] = 0;  // zeros first
    for (int i = cnt0; i < cnt0 + cnt1; i++) arr[i] = 1;  // then ones
    for (int i = cnt0 + cnt1; i < cnt0 + cnt1 + cnt2 && i < n; i++) arr[i] = 2;  // then twos
}

int main() {
    vector<vector<int>> tests = {{0, 2, 1, 2, 0, 1}, {}, {1}, {2, 2, 2}, {2, 1, 0}, {0, 0, 1, 1, 2, 2}, {1, 0, 2, 1, 0, 2, 0}};
    for (auto a : tests) {
        string before = show(a);
        sortByCounting(a);
        cout << before << " -> " << show(a) << "\n";
    }
    return 0;
}
