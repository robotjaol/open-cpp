# Test Cases: GCD and LCM

Output format: `<gcd> <lcm>`, or `<gcd> Overflow` when the LCM is larger than 9223372036854775807.
Values were verified with Python (`math.gcd` and exact integer arithmetic).

## Test 1 | basic | Classic example

**Input**
```text
12 18
```

**Expected output**
```text
6 36
```

## Test 2 | basic | Coprime numbers

For coprime numbers the LCM is the product.

**Input**
```text
7 13
```

**Expected output**
```text
1 91
```

## Test 3 | normal | Larger common factor

**Input**
```text
100 75
```

**Expected output**
```text
25 300
```

## Test 4 | normal | First number larger

**Input**
```text
48 18
```

**Expected output**
```text
6 144
```

## Test 5 | edge | Equal numbers

**Input**
```text
5 5
```

**Expected output**
```text
5 5
```

## Test 6 | edge | Both one

**Input**
```text
1 1
```

**Expected output**
```text
1 1
```

## Test 7 | edge | One divides the other

**Input**
```text
6 3
```

**Expected output**
```text
3 6
```

## Test 8 | boundary | Maximum equal values

**Input**
```text
1000000000000000000 1000000000000000000
```

**Expected output**
```text
1000000000000000000 1000000000000000000
```

## Test 9 | boundary | LCM just below the 64-bit limit

`3037000500 * 3037000499 = 9223372033963249500`, which is less than 9223372036854775807.

**Input**
```text
3037000500 3037000499
```

**Expected output**
```text
1 9223372033963249500
```

## Test 10 | boundary | LCM just above the 64-bit limit

`3037000500 * 3037000501` is larger than 9223372036854775807.

**Input**
```text
3037000500 3037000501
```

**Expected output**
```text
1 Overflow
```

## Test 11 | boundary | 2^32 and 2^32 - 1

**Input**
```text
4294967296 4294967295
```

**Expected output**
```text
1 Overflow
```

## Test 12 | invalid | Zero is not allowed

**Input**
```text
0 5
```

**Expected output**
```text
Invalid input
```

## Test 13 | invalid | Above the limit

**Input**
```text
1000000000000000001 1
```

**Expected output**
```text
Invalid input
```
