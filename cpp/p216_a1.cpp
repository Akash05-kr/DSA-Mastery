#include <bits/stdc++.h>
using namespace std;

vector<int> asteroidCollision(const vector<int>& asteroids) {
    vector<int> st;
    for (int a : asteroids) {
        if (a > 0) {
            st.push_back(a);
        } else {
            while (!st.empty() && st.back() > 0 && st.back() < -a) {
                st.pop_back();
            }
            if (!st.empty() && st.back() == -a) {
                st.pop_back();
            } else if (st.empty() || st.back() < 0) {
                st.push_back(a);
            }
        }
    }
    return st;
}

int main() {
    auto r1 = asteroidCollision({10, 20, -10});
    cout << "["; for (size_t i = 0; i < r1.size(); i++) cout << (i ? "," : "") << r1[i]; cout << "]\n";
    auto r2 = asteroidCollision({2, -2});
    cout << "["; for (size_t i = 0; i < r2.size(); i++) cout << (i ? "," : "") << r2[i]; cout << "]\n";
    auto r3 = asteroidCollision({-2, -1, 1, 2});
    cout << "["; for (size_t i = 0; i < r3.size(); i++) cout << (i ? "," : "") << r3[i]; cout << "]\n";
    return 0;
}
