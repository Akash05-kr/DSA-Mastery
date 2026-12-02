#include <bits/stdc++.h>
using namespace std;

bool isSafeQueen(int row, int col, const vector<string>& board, int n) {
    for (int j = 0; j < col; j++) if (board[row][j] == 'Q') return false;
    for (int i = row, j = col; i >= 0 && j >= 0; i--, j--) if (board[i][j] == 'Q') return false;
    for (int i = row, j = col; i < n && j >= 0; i++, j--) if (board[i][j] == 'Q') return false;
    return true;
}

void solveNQueensScan(int col, vector<string>& board, vector<vector<string>>& ans, int n) {
    if (col == n) { ans.push_back(board); return; }
    for (int row = 0; row < n; row++) {
        if (isSafeQueen(row, col, board, n)) {
            board[row][col] = 'Q';
            solveNQueensScan(col + 1, board, ans, n);
            board[row][col] = '.';
        }
    }
}

int main() {
    int n = 4;
    vector<string> board(n, string(n, '.'));
    vector<vector<string>> ans;
    solveNQueensScan(0, board, ans, n);
    cout << "Solutions for N=4: " << ans.size() << "\n";
    return 0;
}
