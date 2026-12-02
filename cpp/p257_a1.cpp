#include <bits/stdc++.h>
using namespace std;

bool lemonadeChange(const vector<int>& bills) {
    int five = 0, ten = 0;
    for (int bill : bills) {
        if (bill == 5) {
            five++;
        } else if (bill == 10) {
            if (five == 0) return false;
            five--;
            ten++;
        } else { // bill == 20: prefer giving 10 + 5 over 5 + 5 + 5!
            if (ten > 0 && five > 0) { ten--; five--; }
            else if (five >= 3) five -= 3;
            else return false;
        }
    }
    return true;
}

int main() {
    cout << boolalpha << lemonadeChange({5, 5, 5, 10, 20}) << "\n";
    cout << boolalpha << lemonadeChange({5, 5, 10, 10, 20}) << "\n";
    return 0;
}
