#include <bits/stdc++.h>
using namespace std;

void genNoConsecOnes(int n, string& curr, vector<string>& result) {
    if ((int)curr.size() == n) {
        result.push_back(curr);
        return;
    }
    curr.push_back('0');
    genNoConsecOnes(n, curr, result);
    curr.pop_back();

    if (curr.empty() || curr.back() != '1') {
        curr.push_back('1');
        genNoConsecOnes(n, curr, result);
        curr.pop_back();
    }
}

int main() {
    vector<string> res;
    string curr;
    genNoConsecOnes(3, curr, res);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
