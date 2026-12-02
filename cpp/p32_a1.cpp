#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void rotateRightByOne(vector<int>& a) {
    int n = (int)a.size();
    if (n < 2) return;
    int last = a[n - 1];
    for (int i = n - 1; i > 0; i--) a[i] = a[i - 1];  // shift right, back to front
    a[0] = last;
}
void rotateLeftByOne(vector<int>& a) {
    int n = (int)a.size();
    if (n < 2) return;
    int first = a[0];
    for (int i = 0; i < n - 1; i++) a[i] = a[i + 1];  // shift left, front to back
    a[n - 1] = first;
}
void rotateRight(vector<int>& a, int k) {
    int n = (int)a.size();
    if (n == 0) return;
    k %= n;  // normalise: rotating by n changes nothing
    while (k--) rotateRightByOne(a);
}
void rotateLeft(vector<int>& a, int k) {
    int n = (int)a.size();
    if (n == 0) return;
    k %= n;
    while (k--) rotateLeftByOne(a);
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
