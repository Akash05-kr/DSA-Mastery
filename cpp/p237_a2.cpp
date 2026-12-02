#include <bits/stdc++.h>
using namespace std;

string minWindowSubsequence(const string& s1, const string& s2) {
    int n = (int)s1.size(), m = (int)s2.size();
    if (m == 0 || n < m) return "";
    vector<vector<int>> nextPos(n + 1, vector<int>(26, -1));
    for (int i = n - 1; i >= 0; i--) {
        nextPos[i] = nextPos[i + 1];
        nextPos[i][s1[i] - 'a'] = i;
    }
    int bestStart = -1, minLen = INT_MAX;
    for (int start = 0; start < n; start++) {
        if (s1[start] != s2[0]) continue;
        int idx = start;
        bool ok = true;
        for (int j = 0; j < m; j++) {
            if (idx > n || (idx = nextPos[idx][s2[j] - 'a']) == -1) { ok = false; break; }
            idx++;
        }
        if (ok) {
            int len = idx - start;
            if (len < minLen) { minLen = len; bestStart = start; }
        }
    }
    return bestStart == -1 ? "" : s1.substr(bestStart, minLen);
}

int main() {
    cout << minWindowSubsequence("abcdebdde", "bde") << "\n";
    cout << "[" << minWindowSubsequence("jmeqksfrsdcmsiwvaovztaqenprpvnbstl", "u") << "]\n";
    return 0;
}
