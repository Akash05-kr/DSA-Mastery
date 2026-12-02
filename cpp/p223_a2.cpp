#include <bits/stdc++.h>
using namespace std;

int celebrity(const vector<vector<int>>& M) {
    int n = (int)M.size();
    if (n == 0) return -1;
    int top = 0, down = n - 1;
    while (top < down) {
        if (M[top][down] == 1) top++;
        else if (M[down][top] == 1) down--;
        else { top++; down--; }
    }
    if (top >= n) return -1;
    for (int i = 0; i < n; i++) {
        if (i != top && (M[top][i] == 1 || M[i][top] == 0)) return -1;
    }
    return top;
}

int main() {
    cout << celebrity({{0,1,1,0},{0,0,0,0},{1,1,0,0},{0,1,1,0}}) << "\n";
    cout << celebrity({{0,0},{0,0}}) << "\n";
    return 0;
}
