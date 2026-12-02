#include <bits/stdc++.h>
using namespace std;

string longestCommonPrefix(vector<string> strs) {
    if (strs.empty()) return "";
    sort(strs.begin(), strs.end());
    const string& first = strs.front();
    const string& last = strs.back();
    size_t i = 0, limit = min(first.size(), last.size());
    while (i < limit && first[i] == last[i]) i++;
    return first.substr(0, i);
}

int main() {
    cout << longestCommonPrefix({"flower", "flow", "flight"}) << "\n";
    cout << "[" << longestCommonPrefix({"apple", "banana", "grape"}) << "]\n";
    cout << longestCommonPrefix({"interview", "internet", "internal", "interval"}) << "\n";
    return 0;
}
