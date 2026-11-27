# Test Cases: Sum of Two Numbers

Expected outputs were calculated by hand and cross-checked with an independent Python script (Python integers never overflow).

## Test 1 | basic | Two small positive numbers

**Input**
```text
2 3
```

**Expected output**
```text
5
```

## Test 2 | basic | Opposite numbers cancel

**Input**
```text
-5 5
```

**Expected output**
```text
0
```

## Test 3 | normal | Mixed signs

**Input**
```text
123456 -654321
```

**Expected output**
```text
-530865
```

## Test 4 | boundary | Result does not fit in 32 bits

`2000000000 + 2000000000 = 4000000000`, which is larger than the 32-bit `int` maximum of 2147483647.

**Input**
```text
2000000000 2000000000
```

**Expected output**
```text
4000000000
```

## Test 5 | boundary | Largest allowed inputs

**Input**
```text
4000000000000000000 4000000000000000000
```

**Expected output**
```text
8000000000000000000
```

## Test 6 | boundary | Smallest allowed inputs

**Input**
```text
-4000000000000000000 -4000000000000000000
```

**Expected output**
```text
-8000000000000000000
```

## Test 7 | edge | Both zero

**Input**
```text
0 0
```

**Expected output**
```text
0
```

## Test 8 | edge | Numbers on separate lines

**Input**
```text
7
8
```

**Expected output**
```text
15
```

## Test 9 | invalid | First value is not a number

**Input**
```text
abc 5
```

**Expected output**
```text
Invalid input
```

## Test 10 | invalid | Value above the allowed limit

**Input**
```text
4000000000000000001 1
```

**Expected output**
```text
Invalid input
```

## Test 11 | invalid | Only one number given

**Input**
```text
5
```

**Expected output**
```text
Invalid input
```
