#include <bits/stdc++.h>
using namespace std;

struct Job {
    int id, dead, profit;
};

pair<int, int> jobScheduling(vector<Job> jobs) {
    if (jobs.empty()) return {0, 0};
    sort(jobs.begin(), jobs.end(), [](const Job& a, const Job& b) {
        return a.profit > b.profit;
    });
    int maxDead = 0;
    for (const auto& j : jobs) maxDead = max(maxDead, j.dead);
    vector<int> slot(maxDead + 1, -1);
    int cnt = 0, profit = 0;
    for (const auto& jb : jobs) {
        for (int t = jb.dead; t >= 1; t--) {
            if (slot[t] == -1) {
                slot[t] = jb.id;
                cnt++;
                profit += jb.profit;
                break;
            }
        }
    }
    return {cnt, profit};
}

int main() {
    auto r1 = jobScheduling({{1, 4, 20}, {2, 1, 10}, {3, 1, 40}, {4, 1, 30}});
    cout << r1.first << " " << r1.second << "\n";
    auto r2 = jobScheduling({{1, 4, 20}, {2, 1, 10}, {3, 2, 40}, {4, 2, 30}});
    cout << r2.first << " " << r2.second << "\n";
    return 0;
}
