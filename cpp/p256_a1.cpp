#include <bits/stdc++.h>
using namespace std;

vector<int> minIndianCoins(int V) {
    static const int coins[] = {1, 2, 5, 10, 20, 50, 100, 500, 1000};
    vector<int> ans;
    for (int i = 8; i >= 0; i--) {
        while (V >= coins[i]) {
            V -= coins[i];
            ans.push_back(coins[i]);
        }
    }
    return ans;
}

int main() {
    auto r1 = minIndianCoins(121);
    cout << r1.size() << ": ";
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\n";
    auto r2 = minIndianCoins(70);
    cout << r2.size() << ": ";
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\n";
    return 0;
}
