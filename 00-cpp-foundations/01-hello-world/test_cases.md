# Test Cases: Hello World

Expected outputs were worked out by hand from the rules in `problem.md`, not copied from program output.
A line that contains only spaces is written inside the input block as spaces.

## Test 1 | basic | No input at all

**Input**
```text
```

**Expected output**
```text
Hello, World!
```

## Test 2 | basic | A simple name

**Input**
```text
Ada
```

**Expected output**
```text
Hello, Ada!
```

## Test 3 | normal | Name with a space inside

**Input**
```text
Grace Hopper
```

**Expected output**
```text
Hello, Grace Hopper!
```

## Test 4 | boundary | One-character name

**Input**
```text
X
```

**Expected output**
```text
Hello, X!
```

## Test 5 | edge | Line with only spaces

**Input**
```text
   
```

**Expected output**
```text
Hello, World!
```

## Test 6 | edge | Spaces around the name are removed

**Input**
```text
  Linus  
```

**Expected output**
```text
Hello, Linus!
```

## Test 7 | edge | Only the first line is read

The first line is empty, so the name on the second line is ignored.

**Input**
```text

Bob
```

**Expected output**
```text
Hello, World!
```

## Test 8 | normal | Non-ASCII bytes pass through unchanged

**Input**
```text
Zoë
```

**Expected output**
```text
Hello, Zoë!
```
