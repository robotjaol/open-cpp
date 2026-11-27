// Problem: Palindrome Number
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>

namespace {

// Approach 1: compare the digits as text. Simple and clear.
[[maybe_unused]] bool isPalindromeByString(long long n) {
    if (n < 0) {
        return false;  // the minus sign has no mirror at the other end
    }
    const std::string digits = std::to_string(n);
    return std::equal(digits.begin(), digits.begin() + static_cast<long>(digits.size() / 2),
                      digits.rbegin());
}

// Approach 2: reverse only the second half of the number.
// No strings, no overflow risk (the half has at most 10 digits).
bool isPalindromeByHalf(long long n) {
    if (n < 0) {
        return false;
    }
    // A number ending in 0 can only be a palindrome if it is 0 itself,
    // because a number never starts with 0.
    if (n != 0 && n % 10 == 0) {
        return false;
    }
    long long reversedHalf = 0;
    // Move digits from the end of `n` to `reversedHalf` until we pass the middle.
    while (n > reversedHalf) {
        reversedHalf = reversedHalf * 10 + n % 10;
        n /= 10;
    }
    // Even length: n == reversedHalf. Odd length: the middle digit is the
    // last digit of reversedHalf, so drop it with / 10.
    return n == reversedHalf || n == reversedHalf / 10;
}

}  // namespace

int main() {
    long long n = 0;
    if (!(std::cin >> n)) {
        std::cout << "Invalid input\n";
        return 0;
    }

    const bool palindrome = isPalindromeByHalf(n);

#ifdef OPEN_CPP_CROSSCHECK
    assert(palindrome == isPalindromeByString(n));
#endif

    std::cout << (palindrome ? "Palindrome" : "Not palindrome") << '\n';
    return 0;
}
