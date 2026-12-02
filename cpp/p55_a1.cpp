#include <bits/stdc++.h>
using namespace std;


vector<vector<long long>> generateTriangle(int numRows) {
    vector<vector<long long>> triangle;
    for (int i = 0; i < numRows; i++) {
        vector<long long> row(i + 1, 1);  // the first and last entries stay 1
        for (int j = 1; j < i; j++)
            // sum of the two entries above
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j];
        triangle.push_back(row);
    }
    return triangle;
}

int main() {
    for (int n : {5, 0, 1, 6}) {
        auto t = generateTriangle(n);
        cout << "numRows = " << n << ":";
        if (t.empty()) cout << " (empty)";
        for (size_t i = 0; i < t.size(); i++) {
            cout << (i ? " | " : " ") << "[";
            for (size_t j = 0; j < t[i].size(); j++) cout << (j ? ", " : "") << t[i][j];
            cout << "]";
        }
        cout << "\n";
    }
    return 0;
}
