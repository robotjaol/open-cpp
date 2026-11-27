# Test Cases: Fibonacci Sequence

Definition: `F(0) = 0`, `F(1) = 1`, `F(n) = F(n-1) + F(n-2)`.
Large expected values were computed with Python (arbitrary-precision integers).

## Test 1 | basic | F(0)

**Input**
```text
0
```

**Expected output**
```text
0
```

## Test 2 | basic | F(1)

**Input**
```text
1
```

**Expected output**
```text
1
```

## Test 3 | basic | F(2)

**Input**
```text
2
```

**Expected output**
```text
1
```

## Test 4 | normal | F(10)

Sequence: 0 1 1 2 3 5 8 13 21 34 55.

**Input**
```text
10
```

**Expected output**
```text
55
```

## Test 5 | normal | F(50)

**Input**
```text
50
```

**Expected output**
```text
12586269025
```

## Test 6 | boundary | F(90)

**Input**
```text
90
```

**Expected output**
```text
2880067194370816120
```

## Test 7 | boundary | F(92), the last value that fits

**Input**
```text
92
```

**Expected output**
```text
7540113804746346429
```

## Test 8 | boundary | F(93) is outside the contract

**Input**
```text
93
```

**Expected output**
```text
Invalid input
```

## Test 9 | invalid | Negative index

**Input**
```text
-1
```

**Expected output**
```text
Invalid input
```
