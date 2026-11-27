# Test Cases: Maximum of Three Numbers

## Test 1 | basic | Increasing order

**Input**
```text
1 2 3
```

**Expected output**
```text
3
```

## Test 2 | basic | Decreasing order

**Input**
```text
3 2 1
```

**Expected output**
```text
3
```

## Test 3 | normal | Maximum in the middle

**Input**
```text
2 9 4
```

**Expected output**
```text
9
```

## Test 4 | edge | All three equal

**Input**
```text
5 5 5
```

**Expected output**
```text
5
```

## Test 5 | edge | Maximum appears twice

**Input**
```text
7 7 3
```

**Expected output**
```text
7
```

## Test 6 | edge | All negative

**Input**
```text
-1 -2 -3
```

**Expected output**
```text
-1
```

## Test 7 | boundary | Full range of long long

**Input**
```text
-9223372036854775808 0 9223372036854775807
```

**Expected output**
```text
9223372036854775807
```

## Test 8 | boundary | Two copies of the smallest value

**Input**
```text
-9223372036854775808 -9223372036854775808 -9223372036854775807
```

**Expected output**
```text
-9223372036854775807
```

## Test 9 | invalid | Third value is not a number

**Input**
```text
1 2 x
```

**Expected output**
```text
Invalid input
```
