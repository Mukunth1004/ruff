# `verbose-decimal-constructor` (`FURB157`)

```toml
target-version = "py315"
lint.select = ["FURB157"]
```

## Qualified decimal constructor

A decimal constructed from an integer string can instead receive the integer directly. The fix is safe.

```py
import decimal

# snapshot: verbose-decimal-constructor
decimal.Decimal("0")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
 --> src/mdtest_snippet.py:4:17
  |
4 | decimal.Decimal("0")
  |                 ^^^
help: Replace with `0`
  |
3 | # snapshot: verbose-decimal-constructor
  - decimal.Decimal("0")
4 + decimal.Decimal(0)
5 |
  |
```

Passing the integer already needs no change.

```py
decimal.Decimal(0)

```

## Directly imported decimal constructor

<!-- fmt:off -->

The directly imported `Decimal` constructor also accepts integers without converting them from
strings, and non-finite values need no intervening `float` call.

```py
from decimal import Decimal

```

```py
# snapshot: verbose-decimal-constructor
Decimal("0")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
 --> src/mdtest_snippet.py:4:9
  |
4 | Decimal("0")
  |         ^^^
help: Replace with `0`
  |
3 | # snapshot: verbose-decimal-constructor
  - Decimal("0")
4 + Decimal(0)
5 |
  |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("-42")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
 --> src/mdtest_snippet.py:7:9
  |
7 | Decimal("-42")
  |         ^^^^^
help: Replace with `-42`
  |
6 | # snapshot: verbose-decimal-constructor
  - Decimal("-42")
7 + Decimal(-42)
8 |
  |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float("Infinity"))

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:10:9
   |
10 | Decimal(float("Infinity"))
   |         ^^^^^^^^^^^^^^^^^
help: Replace with `"Infinity"`
   |
9  | # snapshot: verbose-decimal-constructor
   - Decimal(float("Infinity"))
10 + Decimal("Infinity")
11 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float("-Infinity"))

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:13:9
   |
13 | Decimal(float("-Infinity"))
   |         ^^^^^^^^^^^^^^^^^^
help: Replace with `"-Infinity"`
   |
12 | # snapshot: verbose-decimal-constructor
   - Decimal(float("-Infinity"))
13 + Decimal("-Infinity")
14 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float("inf"))

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:16:9
   |
16 | Decimal(float("inf"))
   |         ^^^^^^^^^^^^
help: Replace with `"inf"`
   |
15 | # snapshot: verbose-decimal-constructor
   - Decimal(float("inf"))
16 + Decimal("inf")
17 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float("-inf"))

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:19:9
   |
19 | Decimal(float("-inf"))
   |         ^^^^^^^^^^^^^
help: Replace with `"-inf"`
   |
18 | # snapshot: verbose-decimal-constructor
   - Decimal(float("-inf"))
19 + Decimal("-inf")
20 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float("nan"))

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:22:9
   |
22 | Decimal(float("nan"))
   |         ^^^^^^^^^^^^
help: Replace with `"nan"`
   |
21 | # snapshot: verbose-decimal-constructor
   - Decimal(float("nan"))
22 + Decimal("nan")
23 |
   |
```

An integer argument and a non-finite string without a float conversion are already concise.

```py
Decimal(0)
Decimal("Infinity")

```

An integer string with separators can be replaced by an integer.

```py
# snapshot: verbose-decimal-constructor
Decimal("1_000")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:28:9
   |
28 | Decimal("1_000")
   |         ^^^^^^^
help: Replace with `1_000`
   |
27 | # snapshot: verbose-decimal-constructor
   - Decimal("1_000")
28 + Decimal(1_000)
29 |
   |
```

Exponent notation and strings whose decimal precision is meaningful remain unchanged.

```py
Decimal("2e-4")
Decimal("2E-4")
Decimal("_1.234__")
Decimal("2e4")
Decimal("2e+4")
Decimal("2E4")

```

Negative zero, invalid decimal strings, and an extremely long integer string remain unchanged.

```py
Decimal("-0") # Ok
Decimal("_") # Ok
Decimal(" ") # Ok
Decimal("10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000") # Ok

```

When simplifying non-finite floats, the replacement preserves the original string except that
negative NaN is normalized to `"nan"`.

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" +nan "))         # Decimal(" +nan ")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:43:9
   |
43 | Decimal(float(" +nan "))         # Decimal(" +nan ")
   |         ^^^^^^^^^^^^^^^
help: Replace with `" +nan "`
   |
42 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" +nan "))         # Decimal(" +nan ")
43 + Decimal(" +nan ")         # Decimal(" +nan ")
44 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" -nan "))         # Decimal("nan")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:46:9
   |
46 | Decimal(float(" -nan "))         # Decimal("nan")
   |         ^^^^^^^^^^^^^^^
help: Replace with `"nan"`
   |
45 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" -nan "))         # Decimal("nan")
46 + Decimal("nan")         # Decimal("nan")
47 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" inf "))          # Decimal(" inf ")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:49:9
   |
49 | Decimal(float(" inf "))          # Decimal(" inf ")
   |         ^^^^^^^^^^^^^^
help: Replace with `" inf "`
   |
48 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" inf "))          # Decimal(" inf ")
49 + Decimal(" inf ")          # Decimal(" inf ")
50 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" +inf "))         # Decimal(" +inf ")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:52:9
   |
52 | Decimal(float(" +inf "))         # Decimal(" +inf ")
   |         ^^^^^^^^^^^^^^^
help: Replace with `" +inf "`
   |
51 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" +inf "))         # Decimal(" +inf ")
52 + Decimal(" +inf ")         # Decimal(" +inf ")
53 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" -inf "))         # Decimal(" -inf ")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:55:9
   |
55 | Decimal(float(" -inf "))         # Decimal(" -inf ")
   |         ^^^^^^^^^^^^^^^
help: Replace with `" -inf "`
   |
54 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" -inf "))         # Decimal(" -inf ")
55 + Decimal(" -inf ")         # Decimal(" -inf ")
56 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" infinity "))     # Decimal(" infinity ")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:58:9
   |
58 | Decimal(float(" infinity "))     # Decimal(" infinity ")
   |         ^^^^^^^^^^^^^^^^^^^
help: Replace with `" infinity "`
   |
57 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" infinity "))     # Decimal(" infinity ")
58 + Decimal(" infinity ")     # Decimal(" infinity ")
59 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" +infinity "))    # Decimal(" +infinity ")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:61:9
   |
61 | Decimal(float(" +infinity "))    # Decimal(" +infinity ")
   |         ^^^^^^^^^^^^^^^^^^^^
help: Replace with `" +infinity "`
   |
60 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" +infinity "))    # Decimal(" +infinity ")
61 + Decimal(" +infinity ")    # Decimal(" +infinity ")
62 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float(" -infinity "))    # Decimal(" -infinity ")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:64:9
   |
64 | Decimal(float(" -infinity "))    # Decimal(" -infinity ")
   |         ^^^^^^^^^^^^^^^^^^^^
help: Replace with `" -infinity "`
   |
63 | # snapshot: verbose-decimal-constructor
   - Decimal(float(" -infinity "))    # Decimal(" -infinity ")
64 + Decimal(" -infinity ")    # Decimal(" -infinity ")
65 |
   |
```

Named Unicode escapes and mixed-case NaN spellings also normalize negative NaN.

```py
# snapshot: verbose-decimal-constructor
Decimal(float("\N{space}\N{hyPHen-MINus}nan"))

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:67:9
   |
67 | Decimal(float("\N{space}\N{hyPHen-MINus}nan"))
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"nan"`
   |
66 | # snapshot: verbose-decimal-constructor
   - Decimal(float("\N{space}\N{hyPHen-MINus}nan"))
67 + Decimal("nan")
68 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal(float("-nAn"))

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:70:9
   |
70 | Decimal(float("-nAn"))
   |         ^^^^^^^^^^^^^
help: Replace with `"nan"`
   |
69 | # snapshot: verbose-decimal-constructor
   - Decimal(float("-nAn"))
70 + Decimal("nan")
71 |
   |
```

The safe integer fixes retain digit separators, including non-thousands grouping, and normalize
leading zeros.

```py
# snapshot: verbose-decimal-constructor
Decimal("15_000_000")  # Safe fix: normalizes separators, becomes Decimal(15_000_000)

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:73:9
   |
73 | Decimal("15_000_000")  # Safe fix: normalizes separators, becomes Decimal(15_000_000)
   |         ^^^^^^^^^^^^
help: Replace with `15_000_000`
   |
72 | # snapshot: verbose-decimal-constructor
   - Decimal("15_000_000")  # Safe fix: normalizes separators, becomes Decimal(15_000_000)
73 + Decimal(15_000_000)  # Safe fix: normalizes separators, becomes Decimal(15_000_000)
74 |
   |
```

```py
# error: 9 [verbose-decimal-constructor] "Verbose expression in `Decimal` constructor"
Decimal("1_234_567")   # Safe fix: normalizes separators, becomes Decimal(1_234_567)

```

```py
# snapshot: verbose-decimal-constructor
Decimal("-5_000")      # Safe fix: normalizes separators, becomes Decimal(-5_000)

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:79:9
   |
79 | Decimal("-5_000")      # Safe fix: normalizes separators, becomes Decimal(-5_000)
   |         ^^^^^^^^
help: Replace with `-5_000`
   |
78 | # snapshot: verbose-decimal-constructor
   - Decimal("-5_000")      # Safe fix: normalizes separators, becomes Decimal(-5_000)
79 + Decimal(-5_000)      # Safe fix: normalizes separators, becomes Decimal(-5_000)
80 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("+9_999")      # Safe fix: normalizes separators, becomes Decimal(+9_999)

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:82:9
   |
82 | Decimal("+9_999")      # Safe fix: normalizes separators, becomes Decimal(+9_999)
   |         ^^^^^^^^
help: Replace with `+9_999`
   |
81 | # snapshot: verbose-decimal-constructor
   - Decimal("+9_999")      # Safe fix: normalizes separators, becomes Decimal(+9_999)
82 + Decimal(+9_999)      # Safe fix: normalizes separators, becomes Decimal(+9_999)
83 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("12_34_56_78")  # Safe fix: preserves non-thousands separators

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:85:9
   |
85 | Decimal("12_34_56_78")  # Safe fix: preserves non-thousands separators
   |         ^^^^^^^^^^^^^
help: Replace with `12_34_56_78`
   |
84 | # snapshot: verbose-decimal-constructor
   - Decimal("12_34_56_78")  # Safe fix: preserves non-thousands separators
85 + Decimal(12_34_56_78)  # Safe fix: preserves non-thousands separators
86 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("1234_5678")    # Safe fix: preserves non-thousands separators

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:88:9
   |
88 | Decimal("1234_5678")    # Safe fix: preserves non-thousands separators
   |         ^^^^^^^^^^^
help: Replace with `1234_5678`
   |
87 | # snapshot: verbose-decimal-constructor
   - Decimal("1234_5678")    # Safe fix: preserves non-thousands separators
88 + Decimal(1234_5678)    # Safe fix: preserves non-thousands separators
89 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("0001_2345")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:91:9
   |
91 | Decimal("0001_2345")
   |         ^^^^^^^^^^^
help: Replace with `1_2345`
   |
90 | # snapshot: verbose-decimal-constructor
   - Decimal("0001_2345")
91 + Decimal(1_2345)
92 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("000_1_2345")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:94:9
   |
94 | Decimal("000_1_2345")
   |         ^^^^^^^^^^^^
help: Replace with `1_2345`
   |
93 | # snapshot: verbose-decimal-constructor
   - Decimal("000_1_2345")
94 + Decimal(1_2345)
95 |
   |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("000_000")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
  --> src/mdtest_snippet.py:97:9
   |
97 | Decimal("000_000")
   |         ^^^^^^^^^
help: Replace with `0`
   |
96 | # snapshot: verbose-decimal-constructor
   - Decimal("000_000")
97 + Decimal(0)
98 |
   |
```

Underscores preceding a sign are removed when the integer is reconstructed.

```py
# snapshot: verbose-decimal-constructor
Decimal("_-1")      # Should flag as verbose

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
   --> src/mdtest_snippet.py:100:9
    |
100 | Decimal("_-1")      # Should flag as verbose
    |         ^^^^^
help: Replace with `-1`
    |
99  | # snapshot: verbose-decimal-constructor
    - Decimal("_-1")      # Should flag as verbose
100 + Decimal(-1)      # Should flag as verbose
101 |
    |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("_+1")      # Should flag as verbose

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
   --> src/mdtest_snippet.py:103:9
    |
103 | Decimal("_+1")      # Should flag as verbose
    |         ^^^^^
help: Replace with `+1`
    |
102 | # snapshot: verbose-decimal-constructor
    - Decimal("_+1")      # Should flag as verbose
103 + Decimal(+1)      # Should flag as verbose
104 |
    |
```

```py
# snapshot: verbose-decimal-constructor
Decimal("_-1_000")  # Should flag as verbose

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
   --> src/mdtest_snippet.py:106:9
    |
106 | Decimal("_-1_000")  # Should flag as verbose
    |         ^^^^^^^^^
help: Replace with `-1_000`
    |
105 | # snapshot: verbose-decimal-constructor
    - Decimal("_-1_000")  # Should flag as verbose
106 + Decimal(-1_000)  # Should flag as verbose
107 |
    |
```

Removing a comment inside a nested `float` makes the fix unsafe.

```py
Decimal(
    # snapshot: verbose-decimal-constructor
    float(
        # text
        "Infinity"
    )
)

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
   --> src/mdtest_snippet.py:110:5
    |
110 | /     float(
111 | |         # text
112 | |         "Infinity"
113 | |     )
    | |_____^
help: Replace with `"Infinity"`
    |
109 |     # snapshot: verbose-decimal-constructor
    -     float(
    -         # text
    -         "Infinity"
    -     )
110 +     "Infinity"
111 | )
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
