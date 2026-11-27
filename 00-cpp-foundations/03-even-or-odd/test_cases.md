# Test Cases: Even or Odd

An integer is even exactly when it is divisible by 2 (remainder 0). Expected outputs follow from that definition.

## Test 1 | basic | Zero is even

**Input**
```text
0
```

**Expected output**
```text
Even
```

## Test 2 | basic | Small odd number

**Input**
```text
7
```

**Expected output**
```text
Odd
```

## Test 3 | normal | Larger even number

**Input**
```text
123456
```

**Expected output**
```text
Even
```

## Test 4 | edge | Negative odd number

`-1 % 2` is `-1` in C++, which is not 1. A check like `n % 2 == 1` fails here.

**Input**
```text
-1
```

**Expected output**
```text
Odd
```

## Test 5 | edge | Negative even number

**Input**
```text
-2
```

**Expected output**
```text
Even
```

## Test 6 | boundary | Largest long long

**Input**
```text
9223372036854775807
```

**Expected output**
```text
Odd
```

## Test 7 | boundary | Smallest long long

**Input**
```text
-9223372036854775808
```

**Expected output**
```text
Even
```

## Test 8 | invalid | Text instead of a number

**Input**
```text
abc
```

**Expected output**
```text
Invalid input
```

## Test 9 | invalid | Empty input

**Input**
```text
```

**Expected output**
```text
Invalid input
```
