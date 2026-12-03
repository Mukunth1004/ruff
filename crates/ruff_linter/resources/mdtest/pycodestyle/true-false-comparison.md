# `true-false-comparison` (`E712`)

```toml
target-version = "py315"
lint.select = ["E712"]
```

## Boolean comparisons in conditions

Comparing a condition to `True` or `False` is reported. The unsafe fix replaces a simple equality or
inequality test with the condition or its negation. Both operand orders are recognized.

<!-- fmt:off -->

```py
# snapshot: true-false-comparison
if res == True:
    pass

```

```snapshot
error[E712]: Avoid equality comparisons to `True`; use `res:` for truth checks
 --> src/mdtest_snippet.py:2:4
  |
2 | if res == True:
  |    ^^^^^^^^^^^
help: Replace with `res`
  |
1 | # snapshot: true-false-comparison
  - if res == True:
2 + if res:
3 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: true-false-comparison
if res != False:
    pass

```

```snapshot
error[E712]: Avoid inequality comparisons to `False`; use `res:` for truth checks
 --> src/mdtest_snippet.py:6:4
  |
6 | if res != False:
  |    ^^^^^^^^^^^^
help: Replace with `res`
  |
5 | # snapshot: true-false-comparison
  - if res != False:
6 + if res:
7 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: true-false-comparison
if True != res:
    pass

```

```snapshot
error[E712]: Avoid inequality comparisons to `True`; use `not res:` for false checks
  --> src/mdtest_snippet.py:10:4
   |
10 | if True != res:
   |    ^^^^^^^^^^^
help: Replace with `not res`
   |
9  | # snapshot: true-false-comparison
   - if True != res:
10 + if not res:
11 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: true-false-comparison
if False == res:
    pass

```

```snapshot
error[E712]: Avoid equality comparisons to `False`; use `not res:` for false checks
  --> src/mdtest_snippet.py:14:4
   |
14 | if False == res:
   |    ^^^^^^^^^^^^
help: Replace with `not res`
   |
13 | # snapshot: true-false-comparison
   - if False == res:
14 + if not res:
15 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

Subscript expressions receive the same truth-check rewrite.

```py
# snapshot: true-false-comparison
if res[1] == True:
    pass

```

```snapshot
error[E712]: Avoid equality comparisons to `True`; use `res[1]:` for truth checks
  --> src/mdtest_snippet.py:18:4
   |
18 | if res[1] == True:
   |    ^^^^^^^^^^^^^^
help: Replace with `res[1]`
   |
17 | # snapshot: true-false-comparison
   - if res[1] == True:
18 + if res[1]:
19 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: true-false-comparison
if res[1] != False:
    pass

```

```snapshot
error[E712]: Avoid inequality comparisons to `False`; use `res[1]:` for truth checks
  --> src/mdtest_snippet.py:22:4
   |
22 | if res[1] != False:
   |    ^^^^^^^^^^^^^^^
help: Replace with `res[1]`
   |
21 | # snapshot: true-false-comparison
   - if res[1] != False:
22 + if res[1]:
23 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

Both conditions of a nested conditional expression are checked separately. Each fix changes only
its own comparison.

```py
# snapshot: true-false-comparison
# snapshot: true-false-comparison
var = 1 if cond == True else -1 if cond == False else cond

```

```snapshot
error[E712]: Avoid equality comparisons to `True`; use `cond:` for truth checks
  --> src/mdtest_snippet.py:27:12
   |
27 | var = 1 if cond == True else -1 if cond == False else cond
   |            ^^^^^^^^^^^^
help: Replace with `cond`
   |
26 | # snapshot: true-false-comparison
   - var = 1 if cond == True else -1 if cond == False else cond
27 + var = 1 if cond else -1 if cond == False else cond
28 |
   |
note: This is an unsafe fix and may change runtime behavior


error[E712]: Avoid equality comparisons to `False`; use `not cond:` for false checks
  --> src/mdtest_snippet.py:27:36
   |
27 | var = 1 if cond == True else -1 if cond == False else cond
   |                                    ^^^^^^^^^^^^^
help: Replace with `not cond`
   |
26 | # snapshot: true-false-comparison
   - var = 1 if cond == True else -1 if cond == False else cond
27 + var = 1 if cond == True else -1 if not cond else cond
28 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A chained equality and inequality comparison uses the general message and offers an identity-based
rewrite for the whole chain.

```py
# snapshot: true-false-comparison
# error: 4 [true-false-comparison] "Avoid equality comparisons to `True` or `False`"
if res == True != False:
    pass

```

```snapshot
error[E712]: Avoid equality comparisons to `True` or `False`
  --> src/mdtest_snippet.py:31:4
   |
31 | if res == True != False:
   |    ^^^^^^^^^^^^^^^^^^^^
help: Replace comparison
   |
30 | # error: 4 [true-false-comparison] "Avoid equality comparisons to `True` or `False`"
   - if res == True != False:
31 + if res is True is not False:
32 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

Comparing `True` with itself emits only one diagnostic ([#17582](https://github.com/astral-sh/ruff/issues/17582)).

```py
# snapshot: true-false-comparison
if True == True: # No duplicated diagnostic
    pass

```

```snapshot
error[E712]: Avoid equality comparisons to `True`; use `True:` for truth checks
  --> src/mdtest_snippet.py:35:4
   |
35 | if True == True: # No duplicated diagnostic
   |    ^^^^^^^^^^^^
help: Replace with `True`
   |
34 | # snapshot: true-false-comparison
   - if True == True: # No duplicated diagnostic
35 + if True: # No duplicated diagnostic
36 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
