#include <bits/stdc++.h>
using namespace std;

string removeKdigits(const string& num, int k) {
    string st; // Using string directly as monotonic non-decreasing stack
    for (char digit : num) {
        while (!st.empty() && k > 0 && st.back() > digit) {
            st.pop_back();
            k--;
        }
        if (!st.empty() || digit != '0') st.push_back(digit);
    }
    while (!st.empty() && k > 0) {
        st.pop_back();
        k--;
    }
    return st.empty() ? "0" : st;
}

int main() {
    cout << removeKdigits("541892", 2) << "\n";
    cout << removeKdigits("1002991", 3) << "\n";
    cout << removeKdigits("10", 2) << "\n";
    return 0;
}
