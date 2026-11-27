// Problem: Sum of Two Numbers
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <iostream>

namespace {

// The problem limits every input to +/- 4 * 10^18, so the sum is at most
// 8 * 10^18. That is below the largest long long (about 9.22 * 10^18),
// so the addition below can never overflow.
constexpr long long kLimit = 4'000'000'000'000'000'000LL;

bool isInRange(long long value) {
    return -kLimit <= value && value <= kLimit;
}

long long sumOfTwo(long long first, long long second) {
    return first + second;
}

}  // namespace

int main() {
    long long first = 0;
    long long second = 0;

    // `cin >> first >> second` is false if either read fails.
    // A number too large for long long also makes the read fail.
    if (!(std::cin >> first >> second) || !isInRange(first) || !isInRange(second)) {
        std::cout << "Invalid input\n";
        return 0;
    }

    std::cout << sumOfTwo(first, second) << '\n';
    return 0;
}
