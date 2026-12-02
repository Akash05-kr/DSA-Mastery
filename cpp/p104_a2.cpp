#include <bits/stdc++.h>
using namespace std;

bool rotateString(const string& s, const string& goal) {
    if (s.size() != goal.size()) return false;
    return (s + s).find(goal) != string::npos;
}

int main() {
    cout << rotateString("rotation", "tionrota") << "\n";
    cout << rotateString("hello", "lohelx") << "\n";
    cout << rotateString("", "") << "\n";
    return 0;
}
