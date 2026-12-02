#include <bits/stdc++.h>
using namespace std;

vector<int> primeFactorNaive(int n) {
    vector<int> ans;
    for (int i = 2; i <= n; i++) {
        while (n % i == 0) { ans.push_back(i); n /= i; }
    }
    return ans;
}

int main() {
    for (int x : primeFactorNaive(18)) cout << x << " ";
    cout << "\n";
    return 0;
}
