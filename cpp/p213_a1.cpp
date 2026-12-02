#include <bits/stdc++.h>
using namespace std;

int countRightGreaterBrute(const vector<int>& a, int index) {
    int cnt = 0;
    for (int i = index + 1; i < (int)a.size(); i++) if (a[i] > a[index]) cnt++;
    return cnt;
}

int main() {
    vector<int> a = {3, 4, 2, 7, 5, 8, 10, 6};
    cout << countRightGreaterBrute(a, 0) << " " << countRightGreaterBrute(a, 5) << "\n";
    return 0;
}
