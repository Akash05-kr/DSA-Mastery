#include <bits/stdc++.h>
using namespace std;

int maxDepth(const string& s) {
    int depth = 0, best = 0;
    for (char c : s) {
        if (c == '(') {
            depth++;
            best = max(best, depth);
        } else if (c == ')') {
            depth--;
        }
    }
    return best;
}

int main() {
    cout << maxDepth("(1+(2*3)+((8)/4))+1") << "\n";
    cout << maxDepth("(1)+((2))+(((3)))") << "\n";
    cout << maxDepth("((a)+(b))") << "\n";
    return 0;
}
