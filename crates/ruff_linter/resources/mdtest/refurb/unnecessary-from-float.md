# `unnecessary-from-float` (`FURB164`)

```toml
target-version = "py315"
lint.select = ["FURB164"]
```

## Qualified numeric constructors

`Fraction.from_float` can be replaced by direct construction when the argument is a float. This replacement is safe.

```py
import decimal
import fractions

# snapshot: unnecessary-from-float
_ = fractions.Fraction.from_float(4.2)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Fraction` construction
 --> src/mdtest_snippet.py:5:5
  |
5 | _ = fractions.Fraction.from_float(4.2)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
  |
4 | # snapshot: unnecessary-from-float
  - _ = fractions.Fraction.from_float(4.2)
5 + _ = fractions.Fraction(4.2)
6 |
  |
```

The qualified `Decimal` method is also redundant, but its replacement is unsafe because constructing from a float can trigger the decimal context’s `FloatOperation` trap.

```py
# snapshot: unnecessary-from-float
_ = decimal.Decimal.from_float(4.2)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
 --> src/mdtest_snippet.py:8:5
  |
8 | _ = decimal.Decimal.from_float(4.2)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
  |
7 | # snapshot: unnecessary-from-float
  - _ = decimal.Decimal.from_float(4.2)
8 + _ = decimal.Decimal(4.2)
9 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The direct constructor calls are already in the preferred form.

```py
_ = fractions.Fraction(4.2)
_ = decimal.Decimal(4.2)

```

## Directly imported numeric constructors

<!-- fmt:off -->

The directly imported `Fraction` and `Decimal` constructors replace their verbose class methods.
Nested constructions are diagnosed independently.

```py
from decimal import Decimal
from fractions import Fraction

```

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_float(0.1)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Fraction` construction
 --> src/mdtest_snippet.py:5:5
  |
5 | _ = Fraction.from_float(0.1)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
  |
4 | # snapshot: unnecessary-from-float
  - _ = Fraction.from_float(0.1)
5 + _ = Fraction(0.1)
6 |
  |
```

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_float(-0.5)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Fraction` construction
 --> src/mdtest_snippet.py:8:5
  |
8 | _ = Fraction.from_float(-0.5)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
  |
7 | # snapshot: unnecessary-from-float
  - _ = Fraction.from_float(-0.5)
8 + _ = Fraction(-0.5)
9 |
  |
```

```py
# error: 5 [unnecessary-from-float] "Verbose method `from_float` in `Fraction` construction"
_ = Fraction.from_float(5.0)

```

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_decimal(Decimal("4.2"))

```

```snapshot
error[FURB164]: Verbose method `from_decimal` in `Fraction` construction
  --> src/mdtest_snippet.py:14:5
   |
14 | _ = Fraction.from_decimal(Decimal("4.2"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
   |
13 | # snapshot: unnecessary-from-float
   - _ = Fraction.from_decimal(Decimal("4.2"))
14 + _ = Fraction(Decimal("4.2"))
15 |
   |
```

```py
# error: 5 [unnecessary-from-float] "Verbose method `from_decimal` in `Fraction` construction"
_ = Fraction.from_decimal(Decimal("-4.2"))

```

```py
# snapshot: unnecessary-from-float
# snapshot: unnecessary-from-float
_ = Fraction.from_decimal(Decimal.from_float(4.2))

```

```snapshot
error[FURB164]: Verbose method `from_decimal` in `Fraction` construction
  --> src/mdtest_snippet.py:21:5
   |
21 | _ = Fraction.from_decimal(Decimal.from_float(4.2))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
   |
20 | # snapshot: unnecessary-from-float
   - _ = Fraction.from_decimal(Decimal.from_float(4.2))
21 + _ = Fraction(Decimal.from_float(4.2))
22 |
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:21:27
   |
21 | _ = Fraction.from_decimal(Decimal.from_float(4.2))
   |                           ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
20 | # snapshot: unnecessary-from-float
   - _ = Fraction.from_decimal(Decimal.from_float(4.2))
21 + _ = Fraction.from_decimal(Decimal(4.2))
22 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(0.1)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:24:5
   |
24 | _ = Decimal.from_float(0.1)
   |     ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
23 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(0.1)
24 + _ = Decimal(0.1)
25 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(-0.5)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:27:5
   |
27 | _ = Decimal.from_float(-0.5)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
26 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(-0.5)
27 + _ = Decimal(-0.5)
28 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# error: 5 [unnecessary-from-float] "Verbose method `from_float` in `Decimal` construction"
_ = Decimal.from_float(5.0)

```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("inf"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:33:5
   |
33 | _ = Decimal.from_float(float("inf"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
32 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("inf"))
33 + _ = Decimal("inf")
34 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("-inf"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:36:5
   |
36 | _ = Decimal.from_float(float("-inf"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
35 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("-inf"))
36 + _ = Decimal("-inf")
37 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("Infinity"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:39:5
   |
39 | _ = Decimal.from_float(float("Infinity"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
38 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("Infinity"))
39 + _ = Decimal("infinity")
40 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("-Infinity"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:42:5
   |
42 | _ = Decimal.from_float(float("-Infinity"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
41 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("-Infinity"))
42 + _ = Decimal("-infinity")
43 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("nan"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:45:5
   |
45 | _ = Decimal.from_float(float("nan"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
44 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("nan"))
45 + _ = Decimal("nan")
46 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("-NaN "))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:48:5
   |
48 | _ = Decimal.from_float(float("-NaN "))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
47 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("-NaN "))
48 + _ = Decimal("nan")
49 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float(" \n+nan   \t"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:51:5
   |
51 | _ = Decimal.from_float(float(" \n+nan   \t"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
50 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float(" \n+nan   \t"))
51 + _ = Decimal("+nan")
52 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("  iNf \n\t "))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:54:5
   |
54 | _ = Decimal.from_float(float("  iNf \n\t "))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
53 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("  iNf \n\t "))
54 + _ = Decimal("inf")
55 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("   -inF\n \t"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:57:5
   |
57 | _ = Decimal.from_float(float("   -inF\n \t"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
56 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("   -inF\n \t"))
57 + _ = Decimal("-inf")
58 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("  InfinIty \n\t "))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:60:5
   |
60 | _ = Decimal.from_float(float("  InfinIty \n\t "))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
59 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("  InfinIty \n\t "))
60 + _ = Decimal("infinity")
61 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("   -InfinIty\n \t"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:63:5
   |
63 | _ = Decimal.from_float(float("   -InfinIty\n \t"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
62 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float(float("   -InfinIty\n \t"))
63 + _ = Decimal("-infinity")
64 |
   |
```

The reported keyword arguments can be rewritten, but those fixes are unsafe because the constructor
parameter names differ.

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_decimal(dec=Decimal("4.2"))

```

```snapshot
error[FURB164]: Verbose method `from_decimal` in `Fraction` construction
  --> src/mdtest_snippet.py:66:5
   |
66 | _ = Fraction.from_decimal(dec=Decimal("4.2"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
   |
65 | # snapshot: unnecessary-from-float
   - _ = Fraction.from_decimal(dec=Decimal("4.2"))
66 + _ = Fraction(Decimal("4.2"))
67 |
   |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(f=4.2)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:69:5
   |
69 | _ = Decimal.from_float(f=4.2)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
```

Incorrect argument counts or keyword names are reported without a fix.

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_decimal(Decimal("4.2"), 1)

```

```snapshot
error[FURB164]: Verbose method `from_decimal` in `Fraction` construction
  --> src/mdtest_snippet.py:72:5
   |
72 | _ = Fraction.from_decimal(Decimal("4.2"), 1)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(4.2, None)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:75:5
   |
75 | _ = Decimal.from_float(4.2, None)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
```

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_decimal(numerator=Decimal("4.2"))

```

```snapshot
error[FURB164]: Verbose method `from_decimal` in `Fraction` construction
  --> src/mdtest_snippet.py:78:5
   |
78 | _ = Fraction.from_decimal(numerator=Decimal("4.2"))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(value=4.2)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:81:5
   |
81 | _ = Decimal.from_float(value=4.2)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
```

Arguments that may violate the original method’s type restrictions receive unsafe fixes.

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float("4.2")  # Invalid type for from_float

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
  --> src/mdtest_snippet.py:84:5
   |
84 | _ = Decimal.from_float("4.2")  # Invalid type for from_float
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
   |
83 | # snapshot: unnecessary-from-float
   - _ = Decimal.from_float("4.2")  # Invalid type for from_float
84 + _ = Decimal("4.2")  # Invalid type for from_float
85 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_decimal(4.2)  # Invalid type for from_decimal

```

```snapshot
error[FURB164]: Verbose method `from_decimal` in `Fraction` construction
  --> src/mdtest_snippet.py:87:5
   |
87 | _ = Fraction.from_decimal(4.2)  # Invalid type for from_decimal
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
   |
86 | # snapshot: unnecessary-from-float
   - _ = Fraction.from_decimal(4.2)  # Invalid type for from_decimal
87 + _ = Fraction(4.2)  # Invalid type for from_decimal
88 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_float("4.2")  # Invalid type for from_float

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Fraction` construction
  --> src/mdtest_snippet.py:90:5
   |
90 | _ = Fraction.from_float("4.2")  # Invalid type for from_float
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
   |
89 | # snapshot: unnecessary-from-float
   - _ = Fraction.from_float("4.2")  # Invalid type for from_float
90 + _ = Fraction("4.2")  # Invalid type for from_float
91 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Using the constructors directly needs no change.

```py
_ = Fraction(0.1)
_ = Fraction(-0.5)
_ = Fraction(5.0)
_ = Fraction(Decimal("4.2"))
_ = Fraction(Decimal("-4.2"))
_ = Decimal(0.1)
_ = Decimal(-0.5)
_ = Decimal(5.0)

```

Integer and boolean arguments receive safe fixes. A nested `float("-nan")` call safely simplifies to
`Decimal("nan")`.

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(1)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
   --> src/mdtest_snippet.py:102:5
    |
102 | _ = Decimal.from_float(1)
    |     ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
    |
101 | # snapshot: unnecessary-from-float
    - _ = Decimal.from_float(1)
102 + _ = Decimal(1)
103 |
    |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(True)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
   --> src/mdtest_snippet.py:105:5
    |
105 | _ = Decimal.from_float(True)
    |     ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
    |
104 | # snapshot: unnecessary-from-float
    - _ = Decimal.from_float(True)
105 + _ = Decimal(True)
106 |
    |
```

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(float("-nan"))

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
   --> src/mdtest_snippet.py:108:5
    |
108 | _ = Decimal.from_float(float("-nan"))
    |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
    |
107 | # snapshot: unnecessary-from-float
    - _ = Decimal.from_float(float("-nan"))
108 + _ = Decimal("nan")
109 |
    |
```

The recognized keyword forms on `Fraction` receive safe fixes.

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_float(f=4.2)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Fraction` construction
   --> src/mdtest_snippet.py:111:5
    |
111 | _ = Fraction.from_float(f=4.2)
    |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
    |
110 | # snapshot: unnecessary-from-float
    - _ = Fraction.from_float(f=4.2)
111 + _ = Fraction(4.2)
112 |
    |
```

```py
# snapshot: unnecessary-from-float
_ = Fraction.from_decimal(dec=4)

```

```snapshot
error[FURB164]: Verbose method `from_decimal` in `Fraction` construction
   --> src/mdtest_snippet.py:114:5
    |
114 | _ = Fraction.from_decimal(dec=4)
    |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
    |
113 | # snapshot: unnecessary-from-float
    - _ = Fraction.from_decimal(dec=4)
114 + _ = Fraction(4)
115 |
    |
```

Comments removed between the receiver and method make the fix unsafe.

```py
_ = (
    # snapshot: unnecessary-from-float
    Fraction
    # text
    .from_float(4.2)
)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Fraction` construction
   --> src/mdtest_snippet.py:118:5
    |
118 | /     Fraction
119 | |     # text
120 | |     .from_float(4.2)
    | |____________________^
help: Replace with `Fraction` constructor
    |
117 |     # snapshot: unnecessary-from-float
    -     Fraction
    -     # text
    -     .from_float(4.2)
118 +     Fraction(4.2)
119 | )
    |
note: This is an unsafe fix and may change runtime behavior
```

A comment removed from the method arguments also makes the fix unsafe.

```py
# snapshot: unnecessary-from-float
_ = Decimal.from_float(
    # keep this comment
    float("inf")
)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
   --> src/mdtest_snippet.py:124:5
    |
124 |   _ = Decimal.from_float(
    |  _____^
125 | |     # keep this comment
126 | |     float("inf")
127 | | )
    | |_^
help: Replace with `Decimal` constructor
    |
123 | # snapshot: unnecessary-from-float
    - _ = Decimal.from_float(
    -     # keep this comment
    -     float("inf")
    - )
124 + _ = Decimal("inf")
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
