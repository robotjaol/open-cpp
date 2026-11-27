# Test Cases: Factorial

Expected values were checked with Python's `math.factorial`.

## Test 1 | basic | Zero factorial

By definition `0! = 1` (the empty product).

**Input**
```text
0
```

**Expected output**
```text
1
```

## Test 2 | basic | One

**Input**
```text
1
```

**Expected output**
```text
1
```

## Test 3 | normal | Five

`5! = 5 * 4 * 3 * 2 * 1 = 120`

**Input**
```text
5
```

**Expected output**
```text
120
```

## Test 4 | normal | Twelve (largest value that fits in 32 bits)

**Input**
```text
12
```

**Expected output**
```text
479001600
```

## Test 5 | normal | Ten

**Input**
```text
10
```

**Expected output**
```text
3628800
```

## Test 6 | boundary | Twenty (largest value that fits in 64 bits)

**Input**
```text
20
```

**Expected output**
```text
2432902008176640000
```

## Test 7 | boundary | Twenty-one is outside the contract

`21!` is `51090942171709440000`, larger than the maximum 64-bit value.

**Input**
```text
21
```

**Expected output**
```text
Invalid input
```

## Test 8 | invalid | Negative number

Factorial is not defined for negative integers.

**Input**
```text
-1
```

**Expected output**
```text
Invalid input
```

## Test 9 | invalid | Text instead of a number

**Input**
```text
abc
```

**Expected output**
```text
Invalid input
```
