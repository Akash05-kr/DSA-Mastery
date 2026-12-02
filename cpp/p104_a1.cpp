#include <bits/stdc++.h>
using namespace std;

bool rotateStringBrute(const string& s, const string& goal) {
    if (s.size() != goal.size()) return false;
    if (s.empty()) return true;
    for (size_t i = 0; i < s.size(); i++) {
        if (s.substr(i) + s.substr(0, i) == goal) return true;
    }
    return false;
}

int main() {
    cout << rotateStringBrute("rotation", "tionrota") << "\n";
    cout << rotateStringBrute("hello", "lohelx") << "\n";
    return 0;
}
