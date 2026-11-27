// Problem: Even or Odd
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <cassert>
#include <iostream>

namespace {

// Approach 1: remainder after division by 2.
// In C++ the remainder takes the sign of the dividend, so -3 % 2 is -1, not 1.
// That is why we compare with 0 and never with 1.
bool isEvenByRemainder(long long number) {
    return number % 2 == 0;
}

// Approach 2: look at the lowest bit. Even numbers end in binary ...0.
// Since C++20 signed integers are two's complement, so this is well defined
// for negative numbers too.
[[maybe_unused]] bool isEvenByBit(long long number) {
    return (number & 1LL) == 0;
}

}  // namespace

int main() {
    long long number = 0;
    if (!(std::cin >> number)) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const bool isEven = isEvenByRemainder(number);

#ifdef OPEN_CPP_CROSSCHECK
    // Both approaches must agree on every test input.
    assert(isEven == isEvenByBit(number));
#endif

    std::cout << (isEven ? "Even" : "Odd") << '\n';
    return 0;
}
