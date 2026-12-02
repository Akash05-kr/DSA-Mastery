#include <bits/stdc++.h>
using namespace std;

vector<int> divisorsBrute(int n) {
    vector<int> ans;
    for (int i = 1; i <= n; i++) if (n % i == 0) ans.push_back(i);
    return ans;
}

int main() {
    for (int x : divisorsBrute(6)) cout << x << " ";
    cout << "\n";
    return 0;
}
