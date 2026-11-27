// Problem: Fibonacci Sequence (n-th term)
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <cassert>
#include <iostream>

namespace {

// F(92) = 7540113804746346429 is the last term that fits in a signed 64-bit
// integer. F(93) would overflow.
constexpr int kMaxN = 92;

// Approach 1 (brute force): follow the definition literally.
// It recomputes the same values again and again, so it takes about 1.6^n steps.
// It is only used to cross-check small inputs.
[[maybe_unused]] unsigned long long fibonacciRecursive(int n) {
    if (n < 2) {
        return static_cast<unsigned long long>(n);
    }
    return fibonacciRecursive(n - 1) + fibonacciRecursive(n - 2);
}

// Approach 2 (optimal for this task): keep only the last two terms.
// n steps, constant memory.
unsigned long long fibonacciIterative(int n) {
    unsigned long long previous = 0;  // F(0)
    unsigned long long current = 1;   // F(1)
    for (int step = 0; step < n; ++step) {
        const unsigned long long next = previous + current;
        previous = current;
        current = next;
    }
    return previous;  // after n steps, `previous` holds F(n)
}

}  // namespace

int main() {
    long long n = 0;
    if (!(std::cin >> n) || n < 0 || n > kMaxN) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const unsigned long long result = fibonacciIterative(static_cast<int>(n));

#ifdef OPEN_CPP_CROSSCHECK
    // The recursive version is too slow for large n, so compare small n only.
    if (n <= 25) {
        assert(result == fibonacciRecursive(static_cast<int>(n)));
    }
#endif

    std::cout << result << '\n';
    return 0;
}
