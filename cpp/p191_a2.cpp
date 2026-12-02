#include <bits/stdc++.h>
using namespace std;

vector<int> divisorsSqrt(int n) {
    vector<int> ans;
    if (n <= 0) return ans;
    for (long long i = 1; i * i <= n; i++) {
        if (n % i == 0) {
            ans.push_back((int)i);
            if (i != n / i) ans.push_back((int)(n / i));
        }
    }
    sort(ans.begin(), ans.end());
    return ans;
}

int main() {
    auto d1 = divisorsSqrt(36);
    for (size_t i = 0; i < d1.size(); i++) cout << (i ? " " : "") << d1[i];
    cout << "\n";
    auto d2 = divisorsSqrt(8);
    for (size_t i = 0; i < d2.size(); i++) cout << (i ? " " : "") << d2[i];
    cout << "\n";
    return 0;
}
