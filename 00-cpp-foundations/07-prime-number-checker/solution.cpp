// Problem: Prime Number Checker
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <cassert>
#include <iostream>

namespace {

constexpr long long kMaxN = 1'000'000'000'000LL;  // 10^12

// Approach 1 (brute force): try every divisor from 2 to n-1. O(n).
// Far too slow for large n, used only to cross-check small values.
[[maybe_unused]] bool isPrimeBrute(long long n) {
    if (n < 2) {
        return false;
    }
    for (long long divisor = 2; divisor < n; ++divisor) {
        if (n % divisor == 0) {
            return false;
        }
    }
    return true;
}

// Approach 2 (improved): if n = a * b with a <= b, then a <= sqrt(n).
// So a composite number always has a divisor up to sqrt(n). O(sqrt(n)).
// We test `divisor * divisor <= n` instead of calling sqrt, so no
// floating-point rounding is involved. divisor <= 10^6, so divisor^2 <= 10^12:
// no overflow.
bool isPrimeSqrt(long long n) {
    if (n < 2) {
        return false;
    }
    for (long long divisor = 2; divisor * divisor <= n; ++divisor) {
        if (n % divisor == 0) {
            return false;
        }
    }
    return true;
}

// Approach 3 (optimal here): every prime above 3 has the form 6k-1 or 6k+1,
// so only those divisors need testing. About three times fewer checks than
// approach 2, but the class stays O(sqrt(n)).
[[maybe_unused]] bool isPrimeSixK(long long n) {
    if (n < 2) {
        return false;
    }
    if (n < 4) {
        return true;  // 2 and 3
    }
    if (n % 2 == 0 || n % 3 == 0) {
        return false;
    }
    for (long long divisor = 5; divisor * divisor <= n; divisor += 6) {
        if (n % divisor == 0 || n % (divisor + 2) == 0) {
            return false;
        }
    }
    return true;
}

}  // namespace

int main() {
    long long n = 0;
    if (!(std::cin >> n) || n < 0 || n > kMaxN) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const bool prime = isPrimeSqrt(n);

#ifdef OPEN_CPP_CROSSCHECK
    assert(prime == isPrimeSixK(n));
    if (n <= 20000) {
        assert(prime == isPrimeBrute(n));
    }
#endif

    std::cout << (prime ? "Prime" : "Not prime") << '\n';
    return 0;
}
