#include <bits/stdc++.h>
using namespace std;

int myAtoi(const string& s) {
    size_t i = 0, n = s.size();
    while (i < n && s[i] == ' ') i++;
    int sign = 1;
    if (i < n && (s[i] == '+' || s[i] == '-')) {
        if (s[i] == '-') sign = -1;
        i++;
    }
    long long res = 0;
    while (i < n && isdigit((unsigned char)s[i])) {
        res = res * 10 + (s[i] - '0');
        if (sign == 1 && res > INT_MAX) return INT_MAX;
        if (sign == -1 && -res < INT_MIN) return INT_MIN;
        i++;
    }
    return (int)(sign * res);
}

int main() {
    cout << myAtoi("   -42") << "\n";
    cout << myAtoi("4193 with words") << "\n";
    cout << myAtoi("words and 987") << "\n";
    cout << myAtoi("91283472332") << "\n";
    cout << myAtoi("-91283472332") << "\n";
    return 0;
}
