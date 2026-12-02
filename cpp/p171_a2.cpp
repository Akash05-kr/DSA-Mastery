#include <bits/stdc++.h>
using namespace std;

void solveNQHash(int col, vector<string>& board, int n,
                 vector<int>& leftRow, vector<int>& upperDiag, vector<int>& lowerDiag,
                 vector<vector<string>>& ans) {
    if (col == n) {
        ans.push_back(board);
        return;
    }
    for (int row = 0; row < n; row++) {
        if (leftRow[row] == 0 && lowerDiag[row + col] == 0 && upperDiag[n - 1 + col - row] == 0) {
            board[row][col] = 'Q';
            leftRow[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = 1;
            solveNQHash(col + 1, board, n, leftRow, upperDiag, lowerDiag, ans);
            board[row][col] = '.';
            leftRow[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = 0;
        }
    }
}

vector<vector<string>> solveNQueens(int n) {
    vector<vector<string>> ans;
    if (n <= 0) return ans;
    vector<string> board(n, string(n, '.'));
    vector<int> leftRow(n, 0), lowerDiag(2 * n - 1, 0), upperDiag(2 * n - 1, 0);
    solveNQHash(0, board, n, leftRow, upperDiag, lowerDiag, ans);
    return ans;
}

int main() {
    auto res = solveNQueens(4);
    for (const auto& b : res) {
        for (const auto& r : b) cout << r << "\n";
        cout << "\n";
    }
    return 0;
}
