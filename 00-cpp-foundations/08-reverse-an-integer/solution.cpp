// Problem: Reverse an Integer
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <cassert>
#include <iostream>
#include <string>

namespace {

constexpr unsigned long long kMaxPositive = 9'223'372'036'854'775'807ULL;  // LLONG_MAX
constexpr unsigned long long kMaxNegative = 9'223'372'036'854'775'808ULL;  // -LLONG_MIN

// The magnitude of a number as an unsigned value.
// We cannot use std::abs here: abs(LLONG_MIN) does not fit in long long
// and is undefined behavior. Unsigned arithmetic wraps in a defined way,
// so 0 - (unsigned)n gives the correct magnitude for every n.
unsigned long long magnitudeOf(long long n) {
    const auto asUnsigned = static_cast<unsigned long long>(n);
    return n < 0 ? 0ULL - asUnsigned : asUnsigned;
}

// Approach 1: peel off the last digit with % 10 and push it onto the result.
// The magnitude has at most 19 digits, so its reverse is below 10^19, which
// is smaller than the unsigned 64-bit maximum (about 1.8 * 10^19).
// That means this loop itself can never overflow.
unsigned long long reverseDigits(unsigned long long magnitude) {
    unsigned long long reversed = 0;
    while (magnitude > 0) {
        reversed = reversed * 10 + magnitude % 10;
        magnitude /= 10;
    }
    return reversed;
}

// Approach 2: convert to text, reverse the text, convert back.
[[maybe_unused]] unsigned long long reverseByString(unsigned long long magnitude) {
    std::string digits = std::to_string(magnitude);
    const std::string backwards(digits.rbegin(), digits.rend());
    return std::stoull(backwards);  // leading zeros ("0021") are fine here
}

}  // namespace

int main() {
    long long n = 0;
    if (!(std::cin >> n)) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const bool negative = n < 0;
    const unsigned long long reversed = reverseDigits(magnitudeOf(n));

#ifdef OPEN_CPP_CROSSCHECK
    assert(reversed == reverseByString(magnitudeOf(n)));
#endif

    // The reversed value must fit back into a signed long long with its sign.
    const unsigned long long limit = negative ? kMaxNegative : kMaxPositive;
    if (reversed > limit) {
        std::cout << "Overflow\n";
        return 0;
    }

    if (negative) {
        std::cout << '-';
    }
    std::cout << reversed << '\n';
    return 0;
}
