#include <bits/stdc++.h>
using namespace std;

struct Item {
    int value, weight;
};

double fractionalKnapsack(int W, vector<Item> items) {
    sort(items.begin(), items.end(), [](const Item& a, const Item& b) {
        return (long long)a.value * b.weight > (long long)b.value * a.weight;
    });
    int curWeight = 0;
    double finalValue = 0.0;
    for (const auto& it : items) {
        if (curWeight + it.weight <= W) {
            curWeight += it.weight;
            finalValue += it.value;
        } else {
            int rem = W - curWeight;
            if (it.weight > 0) finalValue += (it.value / (double)it.weight) * rem;
            break;
        }
    }
    return finalValue;
}

int main() {
    cout << fixed << setprecision(6) << fractionalKnapsack(50, {{100, 20}, {60, 10}, {120, 30}}) << "\n";
    return 0;
}
