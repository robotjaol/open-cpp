// Problem: Maximum of Three Numbers
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <algorithm>
#include <cassert>
#include <iostream>

namespace {

// Approach 1: keep the best value seen so far and compare it with each new one.
long long maxByComparison(long long first, long long second, long long third) {
    long long best = first;
    if (second > best) {
        best = second;
    }
    if (third > best) {
        best = third;
    }
    return best;
}

// Approach 2: let the standard library do it. Taking an initializer list is
// the clearest way to compare more than two values.
[[maybe_unused]] long long maxByLibrary(long long first, long long second, long long third) {
    return std::max({first, second, third});
}

}  // namespace

int main() {
    long long first = 0;
    long long second = 0;
    long long third = 0;
    if (!(std::cin >> first >> second >> third)) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const long long result = maxByComparison(first, second, third);

#ifdef OPEN_CPP_CROSSCHECK
    assert(result == maxByLibrary(first, second, third));
#endif

    std::cout << result << '\n';
    return 0;
}
