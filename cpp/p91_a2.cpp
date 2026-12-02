#include <bits/stdc++.h>
using namespace std;

int numberOfGasStationsRequired(long double dist, const vector<int>& arr) {
    int cnt = 0;
    for (size_t i = 1; i < arr.size(); i++) {
        long double gap = (long double)arr[i] - arr[i - 1];
        int stations = (int)(gap / dist);
        if (gap == dist * stations) stations--;
        cnt += max(0, stations);
    }
    return cnt;
}

double minimiseMaxDistance(const vector<int>& arr, int k) {
    int n = (int)arr.size();
    if (n <= 1) return 0.0;
    long double low = 0, high = 0;
    for (int i = 0; i < n - 1; i++) {
        high = max(high, (long double)(arr[i + 1] - arr[i]));
    }
    const long double precision = 1e-6;
    while (high - low > precision) {
        long double mid = (low + high) / 2.0L;
        if (numberOfGasStationsRequired(mid, arr) > k) low = mid;
        else high = mid;
    }
    return (double)high;
}

int main() {
    cout << fixed << setprecision(6);
    cout << minimiseMaxDistance({1, 2, 3, 4, 5}, 4) << "\n";
    cout << minimiseMaxDistance({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 1) << "\n";
    return 0;
}
