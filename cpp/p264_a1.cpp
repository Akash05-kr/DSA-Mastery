#include <bits/stdc++.h>
using namespace std;

int candyTwoPass(const vector<int>& ratings) {
    int n = (int)ratings.size();
    vector<int> candies(n, 1);
    for (int i = 1; i < n; i++) {
        if (ratings[i] > ratings[i - 1]) candies[i] = candies[i - 1] + 1;
    }
    for (int i = n - 2; i >= 0; i--) {
        if (ratings[i] > ratings[i + 1]) candies[i] = max(candies[i], candies[i + 1] + 1);
    }
    return accumulate(candies.begin(), candies.end(), 0);
}

int main() {
    cout << candyTwoPass({1, 0, 5}) << "\n";
    return 0;
}
