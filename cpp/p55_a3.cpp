#include <bits/stdc++.h>
using namespace std;


long long pascalElement(int r, int c) {  // element in row r, column c (both 1-indexed)
    int n = r - 1, k = c - 1;
    if (k < 0 || k > n) return 0;  // outside the triangle
    k = min(k, n - k);  // symmetry C(n,k) = C(n,n-k): shorter loop
    long long result = 1;
    for (int i = 0; i < k; i++) {
        result = result * (n - i) / (i + 1);  // stays an exact integer after every step
    }
    return result;
}

vector<vector<long long>> generateTriangle(int numRows) {  // reference for the cross-check
    vector<vector<long long>> triangle;
    for (int i = 0; i < numRows; i++) {
        vector<long long> row(i + 1, 1);
        for (int j = 1; j < i; j++) row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j];
        triangle.push_back(row);
    }
    return triangle;
}

int main() {
    vector<pair<int, int>> tests = {{5, 3}, {1, 1}, {10, 5}, {6, 1}, {6, 6}, {4, 5}, {20, 10}, {30, 15}};
    for (auto [r, c] : tests) cout << "element(" << r << ", " << c << ") = " << pascalElement(r, c) << "\n";
    auto t = generateTriangle(25);
    bool ok = true;
    for (int r = 1; r <= 25; r++)
        for (int c = 1; c <= r; c++)
            if (pascalElement(r, c) != t[r - 1][c - 1]) ok = false;
    cout << "all (r, c) up to 25 " << (ok ? "agree with the full triangle" : "MISMATCH") << "\n";
    return 0;
}
