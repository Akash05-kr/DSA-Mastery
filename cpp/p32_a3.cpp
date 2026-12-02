#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

void reverseRange(vector<int>& a, int l, int r) {  // reverse a[l..r] in place
    while (l < r) swap(a[l++], a[r--]);
}
void rotateRight(vector<int>& a, int k) {
    int n = (int)a.size();
    if (n == 0) return;
    k %= n;  // missing in the source
    reverseRange(a, 0, n - k - 1);  // reverse the part that stays on the left
    reverseRange(a, n - k, n - 1);  // reverse the last k elements
    reverseRange(a, 0, n - 1);  // reverse everything
}
void rotateLeft(vector<int>& a, int k) {
    int n = (int)a.size();
    if (n == 0) return;
    k %= n;
    reverseRange(a, 0, k - 1);  // reverse the first k elements
    reverseRange(a, k, n - 1);  // reverse the rest
    reverseRange(a, 0, n - 1);  // reverse everything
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
