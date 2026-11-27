# Test Cases: Palindrome Number

A number is a palindrome if its decimal digits read the same forwards and backwards. Negative numbers are never palindromes because of the leading `-`.

## Test 1 | basic | Odd-length palindrome

**Input**
```text
121
```

**Expected output**
```text
Palindrome
```

## Test 2 | basic | Not a palindrome

**Input**
```text
123
```

**Expected output**
```text
Not palindrome
```

## Test 3 | normal | Even-length palindrome

**Input**
```text
1221
```

**Expected output**
```text
Palindrome
```

## Test 4 | normal | Five-digit palindrome

**Input**
```text
12321
```

**Expected output**
```text
Palindrome
```

## Test 5 | edge | Negative number

`-121` reads `121-` backwards.

**Input**
```text
-121
```

**Expected output**
```text
Not palindrome
```

## Test 6 | edge | Zero

**Input**
```text
0
```

**Expected output**
```text
Palindrome
```

## Test 7 | edge | Single digit

**Input**
```text
7
```

**Expected output**
```text
Palindrome
```

## Test 8 | edge | Ends with zero

`10` backwards is `01`, which is not `10`.

**Input**
```text
10
```

**Expected output**
```text
Not palindrome
```

## Test 9 | edge | Ends with zeros, longer

**Input**
```text
100
```

**Expected output**
```text
Not palindrome
```

## Test 10 | boundary | 18-digit palindrome (even length)

**Input**
```text
100000000000000001
```

**Expected output**
```text
Palindrome
```

## Test 11 | boundary | 19-digit palindrome (odd length)

**Input**
```text
1000000000000000001
```

**Expected output**
```text
Palindrome
```

## Test 12 | boundary | LLONG_MAX is not a palindrome

**Input**
```text
9223372036854775807
```

**Expected output**
```text
Not palindrome
```

## Test 13 | invalid | Not a number

**Input**
```text
abc
```

**Expected output**
```text
Invalid input
```
