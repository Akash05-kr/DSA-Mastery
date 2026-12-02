#include <bits/stdc++.h>
using namespace std;

int solveAtoi(const string& s, int idx, long long num, int sign) {
    if (idx >= (int)s.size() || !isdigit((unsigned char)s[idx])) {
        return (int)(sign * num);
    }
    num = num * 10 + (s[idx] - '0');
    long long signedVal = sign * num;
    if (signedVal <= INT_MIN) return INT_MIN;
    if (signedVal >= INT_MAX) return INT_MAX;
    return solveAtoi(s, idx + 1, num, sign);
}

int myAtoi(const string& s) {
    int n = (int)s.size(), i = 0;
    while (i < n && s[i] == ' ') i++;
    int sign = 1;
    if (i < n && (s[i] == '+' || s[i] == '-')) {
        if (s[i] == '-') sign = -1;
        i++;
    }
    return solveAtoi(s, i, 0, sign);
}

int main() {
    cout << myAtoi(" -12345") << "\n";
    cout << myAtoi("4193 with words") << "\n";
    cout << myAtoi("-91283472332") << "\n";
    return 0;
}
