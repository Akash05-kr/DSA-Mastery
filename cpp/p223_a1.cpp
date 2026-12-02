#include <bits/stdc++.h>
using namespace std;

int celebrityBrute(const vector<vector<int>>& M) {
    int n = (int)M.size();
    vector<int> iKnow(n, 0), knowMe(n, 0);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (i != j && M[i][j] == 1) { iKnow[i]++; knowMe[j]++; }
        }
    }
    for (int i = 0; i < n; i++) {
        if (knowMe[i] == n - 1 && iKnow[i] == 0) return i;
    }
    return -1;
}

int main() {
    cout << celebrityBrute({{0,1,1,0},{0,0,0,0},{1,1,0,0},{0,1,1,0}}) << "\n";
    return 0;
}
