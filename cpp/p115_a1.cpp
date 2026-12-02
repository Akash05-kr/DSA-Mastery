#include <bits/stdc++.h>
using namespace std;

string countAndSay(int n) {
    if (n <= 0) return "";
    string res = "1";
    for (int i = 1; i < n; i++) {
        string next;
        int cnt = 1;
        for (size_t j = 1; j < res.size(); j++) {
            if (res[j] == res[j - 1]) cnt++;
            else {
                next += to_string(cnt) + res[j - 1];
                cnt = 1;
            }
        }
        next += to_string(cnt) + res.back();
        res = move(next);
    }
    return res;
}

int main() {
    for (int k = 1; k <= 5; k++) cout << k << ": " << countAndSay(k) << "\n";
    return 0;
}
