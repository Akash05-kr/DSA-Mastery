#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

int missingHash(const vector<int>& a, int N) {
    vector<int> seen(N + 1, 0);  // a vector replaces the non-standard VLA in the source
    for (int x : a) seen[x]++;  // mark every number that occurs
    for (int i = 1; i <= N; i++)
        if (seen[i] == 0) return i;  // the unmarked one is missing
    return -1;
}

int main() {
    vector<pair<int, vector<int>>> tests = {{5, {1, 2, 4, 5}}, {1, {}}, {2, {2}}, {2, {1}},
        {10, {1, 2, 3, 4, 5, 6, 7, 8, 9}}, {10, {2, 3, 4, 5, 6, 7, 8, 9, 10}}, {6, {3, 1, 6, 5, 2}}};
    for (const auto& [N, a] : tests)
        cout << "N = " << N << ", " << show(a) << " -> " << missingHash(a, N) << "\n";
    int N = 100000;  // large input: the sum formula needs long long here
    vector<int> big;
    for (int i = 1; i <= N; i++) if (i != 777) big.push_back(i);
    cout << "N = 100000, missing 777 -> " << missingHash(big, N) << "\n";
    return 0;
}
