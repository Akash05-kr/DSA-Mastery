#include <bits/stdc++.h>
using namespace std;

void freqBrute(const vector<int>& a) {
    int n = (int)a.size();
    // visited[j] = j already counted with an earlier equal value
    vector<bool> visited(n, false);
    for (int i = 0; i < n; i++) {
        if (visited[i]) continue;  // this value was already reported
        int count = 1;
        for (int j = i + 1; j < n; j++) {
            if (a[j] == a[i]) {
                visited[j] = true;  // do not report it again later
                count++;
            }
        }
        cout << a[i] << " -> " << count << "\n";
    }
}

int main() {
    vector<vector<int>> tests = {{10, 5, 10, 15, 10, 5}, {-1, 1000000000, -1}};
    for (size_t t = 0; t < tests.size(); t++) {
        cout << "Array " << t + 1 << ":\n";
        freqBrute(tests[t]);
    }
    return 0;
}
