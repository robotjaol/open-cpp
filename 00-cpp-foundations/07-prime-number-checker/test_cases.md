# Test Cases: Prime Number Checker

A prime is an integer greater than 1 whose only positive divisors are 1 and itself.
Large cases were verified with an independent Python trial-division script.

## Test 1 | basic | Zero is not prime

**Input**
```text
0
```

**Expected output**
```text
Not prime
```

## Test 2 | basic | One is not prime

**Input**
```text
1
```

**Expected output**
```text
Not prime
```

## Test 3 | basic | Two is the smallest prime

**Input**
```text
2
```

**Expected output**
```text
Prime
```

## Test 4 | normal | Four is composite

**Input**
```text
4
```

**Expected output**
```text
Not prime
```

## Test 5 | normal | 97 is prime

**Input**
```text
97
```

**Expected output**
```text
Prime
```

## Test 6 | edge | Perfect square of a prime

`49 = 7 * 7`. The divisor 7 equals the square root. A loop that stops at `divisor * divisor < n` would miss it.

**Input**
```text
49
```

**Expected output**
```text
Not prime
```

## Test 7 | normal | A prime above one billion

**Input**
```text
1000000007
```

**Expected output**
```text
Prime
```

## Test 8 | boundary | Largest prime below 10^12

**Input**
```text
999999999989
```

**Expected output**
```text
Prime
```

## Test 9 | boundary | The upper limit itself

**Input**
```text
1000000000000
```

**Expected output**
```text
Not prime
```

## Test 10 | invalid | Negative number

**Input**
```text
-7
```

**Expected output**
```text
Invalid input
```
