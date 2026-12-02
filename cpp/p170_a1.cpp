#include <bits/stdc++.h>
using namespace std;

bool dfsWord(vector<vector<char>>& board, const string& word, int r, int c, int idx) {
    if (idx == (int)word.size()) return true;
    int rows = (int)board.size(), cols = (int)board[0].size();
    if (r < 0 || c < 0 || r >= rows || c >= cols || board[r][c] != word[idx]) return false;
    char saved = board[r][c];
    board[r][c] = '#';
    bool found = dfsWord(board, word, r + 1, c, idx + 1) ||
                 dfsWord(board, word, r - 1, c, idx + 1) ||
                 dfsWord(board, word, r, c + 1, idx + 1) ||
                 dfsWord(board, word, r, c - 1, idx + 1);
    board[r][c] = saved;
    return found;
}

bool exist(vector<vector<char>>& board, const string& word) {
    if (word.empty()) return true;
    if (board.empty() || board[0].empty()) return false;
    for (int i = 0; i < (int)board.size(); i++) {
        for (int j = 0; j < (int)board[0].size(); j++) {
            if (board[i][j] == word[0] && dfsWord(board, word, i, j, 0)) return true;
        }
    }
    return false;
}

int main() {
    vector<vector<char>> board = {
        {'A','B','C','E'},
        {'S','F','C','S'},
        {'A','D','E','E'}
    };
    cout << boolalpha << exist(board, "ABCCED") << "\n";
    cout << boolalpha << exist(board, "SEE") << "\n";
    cout << boolalpha << exist(board, "ABCB") << "\n";
    return 0;
}
