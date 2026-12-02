#include <bits/stdc++.h>
using namespace std;

int findContentChildren(vector<int> student, vector<int> cookie) {
    sort(student.begin(), student.end());
    sort(cookie.begin(), cookie.end());
    int i = 0, j = 0;
    while (i < (int)student.size() && j < (int)cookie.size()) {
        if (cookie[j] >= student[i]) i++;
        j++;
    }
    return i;
}

int main() {
    cout << findContentChildren({1, 2, 3}, {1, 1}) << "\n";
    cout << findContentChildren({1, 2}, {1, 2, 3}) << "\n";
    return 0;
}
