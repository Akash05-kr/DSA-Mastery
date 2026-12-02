#include <bits/stdc++.h>
using namespace std;

vector<char> frequencySort(const string& s) {
    array<pair<int, char>, 26> freq{};
    for (int i = 0; i < 26; i++) freq[i] = {0, (char)('a' + i)};
    for (char c : s) {
        if (c >= 'a' && c <= 'z') freq[c - 'a'].first++;
    }
    sort(freq.begin(), freq.end(), [](const auto& x, const auto& y) {
        if (x.first != y.first) return x.first > y.first;
        return x.second < y.second;
    });
    vector<char> ans;
    for (const auto& [cnt, ch] : freq) {
        if (cnt > 0) ans.push_back(ch);
    }
    return ans;
}

int main() {
    for (char c : frequencySort("tree")) cout << c << " ";
    cout << "\n";
    for (char c : frequencySort("raaaajj")) cout << c << " ";
    cout << "\n";
    return 0;
}
