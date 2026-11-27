#!/usr/bin/env python3
"""Independent check of the expected values written into Level 00 test_cases.md.

Python integers never overflow, so these assertions are an independent source
of truth for the boundary cases. Run: python3 tests/verify_expected_values.py
"""

import math

LL_MAX, LL_MIN = 2**63 - 1, -(2**63)

# 02 Sum of Two Numbers: allowed limit keeps the sum inside long long.
assert 4 * 10**18 + 4 * 10**18 == 8 * 10**18 <= LL_MAX

# 05 Factorial: 20! fits, 21! does not.
assert math.factorial(20) == 2432902008176640000 <= LL_MAX < math.factorial(21)
assert math.factorial(12) == 479001600 and math.factorial(10) == 3628800

# 06 Fibonacci: F(92) fits, F(93) does not.
fib = [0, 1]
for _ in range(2, 100):
    fib.append(fib[-1] + fib[-2])
assert fib[10] == 55 and fib[50] == 12586269025 and fib[90] == 2880067194370816120
assert fib[92] == 7540113804746346429 <= LL_MAX < fib[93]

# 07 Prime Number Checker (trial division reference).
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

for n, expected in [(0, False), (1, False), (2, True), (4, False), (49, False), (97, True),
                    (1000000007, True), (999999999989, True), (10**12, False)]:
    assert is_prime(n) == expected, n

# 08 Reverse an Integer.
def reverse(n: int):
    r = int(str(abs(n))[::-1])
    r = -r if n < 0 else r
    return r if LL_MIN <= r <= LL_MAX else "Overflow"

for n, expected in [(123, 321), (-456, -654), (120, 21), (0, 0), (7, 7), (1000, 1),
                    (LL_MAX, 7085774586302733229), (LL_MIN, -8085774586302733229),
                    (1999999999999999999, "Overflow"), (1000000000000000009, 9000000000000000001),
                    (-1999999999999999999, "Overflow")]:
    assert reverse(n) == expected, n

# 09 Palindrome Number.
for n, expected in [(121, True), (123, False), (1221, True), (12321, True), (-121, False), (0, True),
                    (7, True), (10, False), (100, False), (100000000000000001, True),
                    (1000000000000000001, True), (LL_MAX, False)]:
    assert (n >= 0 and str(n) == str(n)[::-1]) == expected, n

# 10 GCD and LCM.
def gcd_lcm(a: int, b: int):
    g = math.gcd(a, b)
    lcm = a // g * b
    return g, ("Overflow" if lcm > LL_MAX else lcm)

for (a, b), expected in [((12, 18), (6, 36)), ((7, 13), (1, 91)), ((100, 75), (25, 300)),
                         ((48, 18), (6, 144)), ((5, 5), (5, 5)), ((1, 1), (1, 1)), ((6, 3), (3, 6)),
                         ((10**18, 10**18), (10**18, 10**18)),
                         ((3037000500, 3037000499), (1, 9223372033963249500)),
                         ((3037000500, 3037000501), (1, "Overflow")),
                         ((4294967296, 4294967295), (1, "Overflow"))]:
    assert gcd_lcm(a, b) == expected, (a, b)

print("All independent expected-value checks passed.")
