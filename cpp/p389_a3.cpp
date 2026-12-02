#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int findContentChildren(vector<int>& student, vector<int>& cookie) {
        sort(student.begin(), student.end());
        sort(cookie.begin(), cookie.end());
        int i = 0, j = 0;
        while (i < (int)student.size() && j < (int)cookie.size()) {
            if (cookie[j] >= student[i]) i++;
            j++;
        }
        return i;
    }
};

int main() {
    vector<int> s{1, 2, 3}, c{1, 1};
    Solution obj;
    cout << obj.findContentChildren(s, c) << "\n";
    return 0;
}
