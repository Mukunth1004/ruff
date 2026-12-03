# `if-expr-min-max` (`FURB136`)

```toml
target-version = "py315"
lint.select = ["FURB136"]
```

## Selecting the minimum or maximum

A conditional expression selecting one of two compared values can use `min` or `max`. The argument
order preserves which operand wins when their values compare equal.

<!-- fmt:off -->

```py
x = 1
y = 2

x if x > y else y  # snapshot: if-expr-min-max

x if x >= y else y  # snapshot: if-expr-min-max

x if x < y else y  # snapshot: if-expr-min-max

x if x <= y else y  # snapshot: if-expr-min-max

```

```snapshot
error[FURB136]: Replace `x if x > y else y` with `max(y, x)`
 --> src/mdtest_snippet.py:4:1
  |
4 | x if x > y else y  # snapshot: if-expr-min-max
  | ^^^^^^^^^^^^^^^^^
help: Replace with `max(y, x)`
  |
3 |
  - x if x > y else y  # snapshot: if-expr-min-max
4 + max(y, x)  # snapshot: if-expr-min-max
5 |
  |


error[FURB136]: Replace `x if x >= y else y` with `max(x, y)`
 --> src/mdtest_snippet.py:6:1
  |
6 | x if x >= y else y  # snapshot: if-expr-min-max
  | ^^^^^^^^^^^^^^^^^^
help: Replace with `max(x, y)`
  |
5 |
  - x if x >= y else y  # snapshot: if-expr-min-max
6 + max(x, y)  # snapshot: if-expr-min-max
7 |
  |


error[FURB136]: Replace `x if x < y else y` with `min(y, x)`
 --> src/mdtest_snippet.py:8:1
  |
8 | x if x < y else y  # snapshot: if-expr-min-max
  | ^^^^^^^^^^^^^^^^^
help: Replace with `min(y, x)`
  |
7 |
  - x if x < y else y  # snapshot: if-expr-min-max
8 + min(y, x)  # snapshot: if-expr-min-max
9 |
  |


error[FURB136]: Replace `x if x <= y else y` with `min(x, y)`
  --> src/mdtest_snippet.py:10:1
   |
10 | x if x <= y else y  # snapshot: if-expr-min-max
   | ^^^^^^^^^^^^^^^^^^
help: Replace with `min(x, y)`
   |
9  |
   - x if x <= y else y  # snapshot: if-expr-min-max
10 + min(x, y)  # snapshot: if-expr-min-max
11 |
   |
```

<!-- fmt:on -->

Swapping the two expression branches reverses which builtin is needed.

<!-- fmt:off -->

```py
y if x > y else x  # snapshot: if-expr-min-max

y if x >= y else x  # snapshot: if-expr-min-max

y if x < y else x  # snapshot: if-expr-min-max

y if x <= y else x  # snapshot: if-expr-min-max

```

```snapshot
error[FURB136]: Replace `y if x > y else x` with `min(x, y)`
  --> src/mdtest_snippet.py:12:1
   |
12 | y if x > y else x  # snapshot: if-expr-min-max
   | ^^^^^^^^^^^^^^^^^
help: Replace with `min(x, y)`
   |
11 |
   - y if x > y else x  # snapshot: if-expr-min-max
12 + min(x, y)  # snapshot: if-expr-min-max
13 |
   |


error[FURB136]: Replace `y if x >= y else x` with `min(y, x)`
  --> src/mdtest_snippet.py:14:1
   |
14 | y if x >= y else x  # snapshot: if-expr-min-max
   | ^^^^^^^^^^^^^^^^^^
help: Replace with `min(y, x)`
   |
13 |
   - y if x >= y else x  # snapshot: if-expr-min-max
14 + min(y, x)  # snapshot: if-expr-min-max
15 |
   |


error[FURB136]: Replace `y if x < y else x` with `max(x, y)`
  --> src/mdtest_snippet.py:16:1
   |
16 | y if x < y else x  # snapshot: if-expr-min-max
   | ^^^^^^^^^^^^^^^^^
help: Replace with `max(x, y)`
   |
15 |
   - y if x < y else x  # snapshot: if-expr-min-max
16 + max(x, y)  # snapshot: if-expr-min-max
17 |
   |


error[FURB136]: Replace `y if x <= y else x` with `max(y, x)`
  --> src/mdtest_snippet.py:18:1
   |
18 | y if x <= y else x  # snapshot: if-expr-min-max
   | ^^^^^^^^^^^^^^^^^^
help: Replace with `max(y, x)`
   |
17 |
   - y if x <= y else x  # snapshot: if-expr-min-max
18 + max(y, x)  # snapshot: if-expr-min-max
19 |
   |
```

<!-- fmt:on -->

A branch that returns another expression is not rewritten. A multiline comparison receives the
shorter diagnostic message.

<!-- fmt:off -->

```py
x + y if x > y else y  # OK

# snapshot: if-expr-min-max
x if (
    x
    > y
) else y  # FURB136

```

```snapshot
error[FURB136]: Replace `if` expression with `max(y, x)`
  --> src/mdtest_snippet.py:23:1
   |
23 | / x if (
24 | |     x
25 | |     > y
26 | | ) else y  # FURB136
   | |________^
help: Replace with `max(y, x)`
   |
22 | # snapshot: if-expr-min-max
   - x if (
   -     x
   -     > y
   - ) else y  # FURB136
23 + max(y, x)  # FURB136
24 |
   |
```

<!-- fmt:on -->

Removing a comment inside the conditional expression makes the fix unsafe.

<!-- fmt:off -->

```py
highest_score = (
    # snapshot: if-expr-min-max
    x
    # text
    if x > y
    else y
)

```

```snapshot
error[FURB136]: Replace `if` expression with `max(y, x)`
  --> src/mdtest_snippet.py:30:5
   |
30 | /     x
31 | |     # text
32 | |     if x > y
33 | |     else y
   | |__________^
help: Replace with `max(y, x)`
   |
29 |     # snapshot: if-expr-min-max
   -     x
   -     # text
   -     if x > y
   -     else y
30 +     max(y, x)
31 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
