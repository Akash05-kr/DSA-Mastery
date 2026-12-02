#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void rotateRight(vector<int>& a, int k) {
    int n = (int)a.size();
    if (n == 0) return;
    k %= n;
    if (k == 0) return;
    vector<int> temp(a.end() - k, a.end());  // the last k elements
    // shift the rest right, back to front
    for (int i = n - k - 1; i >= 0; i--) a[i + k] = a[i];
    for (int i = 0; i < k; i++) a[i] = temp[i];  // wrapped elements go to the front
}
void rotateLeft(vector<int>& a, int k) {
    int n = (int)a.size();
    if (n == 0) return;
    k %= n;
    if (k == 0) return;
    vector<int> temp(a.begin(), a.begin() + k);  // the first k elements
    for (int i = 0; i < n - k; i++) a[i] = a[i + k]; // shift the rest left, front to back
    for (int i = 0; i < k; i++) a[n - k + i] = temp[i];  // wrapped elements go to the back
}

int main() {
    vector<int> base = {1, 2, 3, 4, 5, 6, 7};
    for (int k : {2, 0, 7, 9}) {  // 0, n and k > n are the interesting cases
        vector<int> r = base, l = base;
        rotateRight(r, k);
        rotateLeft(l, k);
        cout << "k = " << k << ": right " << show(r) << "  left " << show(l) << "\n";
    }
    vector<int> empty;
    rotateRight(empty, 3);
    cout << "empty, k=3: " << show(empty) << "\n";
    vector<int> one = {5};
    rotateLeft(one, 4);
    cout << "single, k=4: " << show(one) << "\n";
    return 0;
}
