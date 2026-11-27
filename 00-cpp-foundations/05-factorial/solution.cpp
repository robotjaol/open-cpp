// Problem: Factorial
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <cassert>
#include <iostream>

namespace {

// 20! = 2432902008176640000 fits in 64 bits. 21! does not.
constexpr int kMaxN = 20;

// Approach 1: loop. Multiply 1 * 2 * ... * n.
unsigned long long factorialIterative(int n) {
    unsigned long long result = 1;
    for (int factor = 2; factor <= n; ++factor) {
        result *= factor;
    }
    return result;
}

// Approach 2: recursion. n! = n * (n-1)!, and 0! = 1 is the base case.
[[maybe_unused]] unsigned long long factorialRecursive(int n) {
    if (n <= 1) {
        return 1;  // base case: stops the recursion
    }
    return static_cast<unsigned long long>(n) * factorialRecursive(n - 1);
}

}  // namespace

int main() {
    long long n = 0;
    if (!(std::cin >> n) || n < 0 || n > kMaxN) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const unsigned long long result = factorialIterative(static_cast<int>(n));

#ifdef OPEN_CPP_CROSSCHECK
    assert(result == factorialRecursive(static_cast<int>(n)));
#endif

    std::cout << result << '\n';
    return 0;
}
