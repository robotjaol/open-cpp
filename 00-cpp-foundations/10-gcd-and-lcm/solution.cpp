// Problem: GCD and LCM
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <cassert>
#include <iostream>
#include <limits>
#include <numeric>

namespace {

constexpr long long kMaxValue = 1'000'000'000'000'000'000LL;  // 10^18

// Approach 1: Euclid's algorithm, loop form.
// gcd(a, b) = gcd(b, a mod b), and gcd(a, 0) = a.
long long gcdIterative(long long a, long long b) {
    while (b != 0) {
        const long long remainder = a % b;
        a = b;
        b = remainder;
    }
    return a;
}

// Approach 2: the same idea written recursively.
[[maybe_unused]] long long gcdRecursive(long long a, long long b) {
    return b == 0 ? a : gcdRecursive(b, a % b);
}

}  // namespace

int main() {
    long long a = 0;
    long long b = 0;
    if (!(std::cin >> a >> b) || a < 1 || b < 1 || a > kMaxValue || b > kMaxValue) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const long long divisor = gcdIterative(a, b);

#ifdef OPEN_CPP_CROSSCHECK
    assert(divisor == gcdRecursive(a, b));
    assert(divisor == std::gcd(a, b));  // standard library reference
#endif

    // lcm(a, b) = a / gcd * b. Dividing first keeps the intermediate value small.
    // The product overflows when (a / gcd) > LLONG_MAX / b, so test that instead
    // of multiplying and looking at the result (signed overflow is undefined).
    const long long reducedA = a / divisor;
    std::cout << divisor << ' ';
    if (reducedA > std::numeric_limits<long long>::max() / b) {
        std::cout << "Overflow\n";
    } else {
        std::cout << reducedA * b << '\n';
    }
    return 0;
}
