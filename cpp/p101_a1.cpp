#include <bits/stdc++.h>
using namespace std;

string largestOddNumber(const string& s) {
    int ind = -1;
    for (int i = (int)s.size() - 1; i >= 0; i--) {
        if ((s[i] - '0') % 2 == 1) {
            ind = i;
            break;
        }
    }
    if (ind == -1) return "";
    int start = 0;
    while (start <= ind && s[start] == '0') start++;
    return s.substr(start, ind - start + 1);
}

int main() {
    cout << largestOddNumber("5347") << "\n";
    cout << largestOddNumber("0214638") << "\n";
    cout << largestOddNumber("4206") << "\n";
    return 0;
}
