#include <bits/stdc++.h>
using namespace std;

string show(const vector<int>& a) {
    string s = "[";
    for (size_t i = 0; i < a.size(); i++) s += (i ? ", " : "") + to_string(a[i]);
    return s + "]";
}

vector<int> intersectionBruteMulti(const vector<int>& a, const vector<int>& b) {
    vector<int> result;
    vector<int> visited(b.size(), 0);  // visited[j] = b[j] was already matched
    for (size_t i = 0; i < a.size(); i++) {
        for (size_t j = 0; j < b.size(); j++) {
            if (!visited[j] && a[i] == b[j]) {
                result.push_back(a[i]);
                visited[j] = 1;  // this copy in b is consumed
                break;  // go to the next a[i]
            }
            if (b[j] > a[i]) break;  // sorted: no later b[j] can equal a[i]
        }
    }
    return result;
}

vector<int> intersectionBruteUnique(const vector<int>& a, const vector<int>& b) {
    vector<int> result;
    for (size_t i = 0; i < a.size(); i++) {
        if (i > 0 && a[i] == a[i - 1]) continue;  // skip repeated values of a
        for (size_t j = 0; j < b.size(); j++) {
            if (a[i] == b[j]) { result.push_back(a[i]); break; }  // once is enough
            if (b[j] > a[i]) break;
        }
    }
    return result;
}

int main() {
    vector<pair<vector<int>, vector<int>>> tests = {
        {{1, 2, 2, 3}, {2, 2, 2}}, {{1, 2, 2, 3, 3, 4, 5, 6}, {2, 3, 3, 5, 6, 6, 7}}, {{}, {1, 2}},
        {{1, 2}, {3, 4}}, {{1, 1}, {1, 1}}, {{1, 2, 3}, {}}};
    for (const auto& [a, b] : tests)
        cout << show(a) << " ^ " << show(b) << " -> multiset " << show(intersectionBruteMulti(a, b)) << ", set " << show(intersectionBruteUnique(a, b)) << "\n";
    return 0;
}
