#include <bits/stdc++.h>
using namespace std;

vector<int> buildSPF(int maxN) {
    vector<int> spf(maxN + 1);
    iota(spf.begin(), spf.end(), 0); // spf[i] = i initially
    for (long long i = 2; i * i <= maxN; i++) {
        if (spf[(size_t)i] == (int)i) {
            for (long long j = i * i; j <= maxN; j += i) {
                if (spf[(size_t)j] == (int)j) spf[(size_t)j] = (int)i;
            }
        }
    }
    return spf;
}

vector<vector<int>> factorizeQueries(const vector<int>& queries) {
    int maxN = 1;
    for (int x : queries) maxN = max(maxN, x);
    vector<int> spf = buildSPF(maxN);
    vector<vector<int>> ans;
    for (int x : queries) {
        vector<int> factors;
        while (x > 1) {
            factors.push_back(spf[x]);
            x /= spf[x];
        }
        ans.push_back(move(factors));
    }
    return ans;
}

int main() {
    auto res = factorizeQueries({2, 3, 4, 5, 6, 36});
    for (const auto& v : res) {
        for (size_t i = 0; i < v.size(); i++) cout << (i ? " " : "") << v[i];
        cout << "\n";
    }
    return 0;
}
