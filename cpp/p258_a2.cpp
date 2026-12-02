#include <bits/stdc++.h>
using namespace std;

bool checkValidString(const string& s) {
    int minOpen = 0, maxOpen = 0;
    for (char c : s) {
        if (c == '(') {
            minOpen++; maxOpen++;
        } else if (c == ')') {
            minOpen--; maxOpen--;
        } else { // '*'
            minOpen--; // as ')'
            maxOpen++; // as '('
        }
        if (maxOpen < 0) return false; // Even turning all '*' to '(' isn't enough!
        minOpen = max(minOpen, 0);     // Clamp invalid <0 branch (use '*' as empty instead)
    }
    return minOpen == 0;
}

int main() {
    cout << (checkValidString("(*))") ? "True" : "False") << "\n";
    cout << (checkValidString("*(()") ? "True" : "False") << "\n";
    cout << (checkValidString("(**(*))") ? "True" : "False") << "\n";
    return 0;
}
