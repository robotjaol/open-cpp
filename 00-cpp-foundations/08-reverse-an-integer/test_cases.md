# Test Cases: Reverse an Integer

Rules: reverse the decimal digits, keep the sign, drop leading zeros of the result.
If the reversed value does not fit in a signed 64-bit integer, print `Overflow`.
Boundary values were verified with Python.

## Test 1 | basic | Positive number

**Input**
```text
123
```

**Expected output**
```text
321
```

## Test 2 | basic | Negative number keeps its sign

**Input**
```text
-456
```

**Expected output**
```text
-654
```

## Test 3 | normal | Trailing zero disappears

`120` reversed is `021`, which is the number 21.

**Input**
```text
120
```

**Expected output**
```text
21
```

## Test 4 | edge | Zero

**Input**
```text
0
```

**Expected output**
```text
0
```

## Test 5 | edge | Single digit

**Input**
```text
7
```

**Expected output**
```text
7
```

## Test 6 | edge | Power of ten

**Input**
```text
1000
```

**Expected output**
```text
1
```

## Test 7 | boundary | LLONG_MAX reverses to a value that still fits

**Input**
```text
9223372036854775807
```

**Expected output**
```text
7085774586302733229
```

## Test 8 | boundary | LLONG_MIN (its absolute value does not fit in long long)

**Input**
```text
-9223372036854775808
```

**Expected output**
```text
-8085774586302733229
```

## Test 9 | boundary | Reversed value is above LLONG_MAX

`1999999999999999999` reversed is `9999999999999999991`, which is larger than 9223372036854775807.

**Input**
```text
1999999999999999999
```

**Expected output**
```text
Overflow
```

## Test 10 | boundary | Large reversed value that just fits

**Input**
```text
1000000000000000009
```

**Expected output**
```text
9000000000000000001
```

## Test 11 | boundary | Negative overflow

**Input**
```text
-1999999999999999999
```

**Expected output**
```text
Overflow
```

## Test 12 | invalid | Not a number

**Input**
```text
abc
```

**Expected output**
```text
Invalid input
```
