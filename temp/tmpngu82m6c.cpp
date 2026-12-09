#include <iostream>
using namespace std;

bool estePrim(long long n) {
    if (n < 2) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;
    for (long long d = 3; d * d <= n; d += 2) {
        if (n % d == 0) return false;
    }
    return true;
}

int main() {
    long long n;
    cout << "Introdu un numar: ";
    cin >> n;

    if (estePrim(n))
        cout << n << " este prim\n";
    else
        cout << n << " nu este prim\n";

    return 0;
}
