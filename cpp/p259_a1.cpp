#include <bits/stdc++.h>
using namespace std;

vector<int> maxMeetings(const vector<int>& start, const vector<int>& end) {
    int n = (int)start.size();
    vector<tuple<int, int, int>> meetings;
    meetings.reserve(n);
    for (int i = 0; i < n; i++) meetings.push_back({end[i], start[i], i + 1});
    sort(meetings.begin(), meetings.end());
    vector<int> order;
    int lastEnd = INT_MIN;
    for (const auto& [e, s, id] : meetings) {
        if (s > lastEnd) {
            order.push_back(id);
            lastEnd = e;
        }
    }
    return order;
}

int main() {
    auto res = maxMeetings({1, 3, 0, 5, 8, 5}, {2, 4, 5, 7, 9, 9});
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\n";
    return 0;
}
