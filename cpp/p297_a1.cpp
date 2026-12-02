#include <bits/stdc++.h>
using namespace std;

// 1 = Preorder, 2 = Inorder, 3 = Postorder
bool isUniqueTreePossible(int a, int b) {
    if (a == b) return false; // Must be two distinct traversals
    bool validPair = (a >= 1 && a <= 3) && (b >= 1 && b <= 3);
    return validPair && (a == 2 || b == 2); // One must be Inorder (2)
}

int main() {
    cout << boolalpha << isUniqueTreePossible(1, 2) << "\n"; // Pre + In -> true
    cout << boolalpha << isUniqueTreePossible(2, 3) << "\n"; // In + Post -> true
    cout << boolalpha << isUniqueTreePossible(1, 3) << "\n"; // Pre + Post -> false
    return 0;
}
