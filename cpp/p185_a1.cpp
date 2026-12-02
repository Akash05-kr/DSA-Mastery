#include <bits/stdc++.h>
using namespace std;

int minBitsFlip(int start, int goal) {
    unsigned int diff = (unsigned int)(start ^ goal);
    int count = 0;
    while (diff > 0) {
        diff &= (diff - 1);
        count++;
    }
    return count;
}

int main() {
    cout << minBitsFlip(10, 7) << "\n";
    cout << minBitsFlip(3, 4) << "\n";
    return 0;
}
