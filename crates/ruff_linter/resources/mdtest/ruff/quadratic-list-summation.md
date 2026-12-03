# `quadratic-list-summation` (`RUF017`)

```toml
target-version = "py314"
lint.select = ["RUF017"]
```

On Python 3.14, the fix uses `functools.reduce` because unpacking comprehensions require Python 3.15.

## Missing imports

```py
lists = [[1, 2], [3, 4]]
sum(lists, [])  # snapshot: quadratic-list-summation
```

```snapshot
error[RUF017]: Avoid quadratic list summation
 --> src/mdtest_snippet.py:2:1
  |
2 | sum(lists, [])  # snapshot: quadratic-list-summation
  | ^^^^^^^^^^^^^^
help: Replace with `functools.reduce`
  |
1 + import functools
2 + import operator
3 | lists = [[1, 2], [3, 4]]
  - sum(lists, [])  # snapshot: quadratic-list-summation
4 + functools.reduce(operator.iadd, lists, [])  # snapshot: quadratic-list-summation
  |
note: This is an unsafe fix and may change runtime behavior
```

## Existing combined import

An existing combined import is reused without generating duplicate edits.

```py
import functools, operator

sum([[1, 2], [3, 4]], [])  # snapshot: quadratic-list-summation
```

```snapshot
error[RUF017]: Avoid quadratic list summation
 --> src/mdtest_snippet.py:3:1
  |
3 | sum([[1, 2], [3, 4]], [])  # snapshot: quadratic-list-summation
  | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `functools.reduce`
  |
2 |
  - sum([[1, 2], [3, 4]], [])  # snapshot: quadratic-list-summation
3 + functools.reduce(operator.iadd, [[1, 2], [3, 4]], [])  # snapshot: quadratic-list-summation
  |
note: This is an unsafe fix and may change runtime behavior
```

## Python 3.15 list inputs

```toml
target-version = "py315"
lint.select = ["RUF017"]
```

<!-- fmt:off -->

On Python 3.15, summing lists with an empty-list start can use an unpacking comprehension.

```py
x = [1, 2, 3]
y = [4, 5, 6]

# snapshot: quadratic-list-summation
sum([x, y], start=[])
# snapshot: quadratic-list-summation
sum([x, y], [])
```

```snapshot
error[RUF017]: Avoid quadratic list summation
 --> src/mdtest_snippet.py:5:1
  |
5 | sum([x, y], start=[])
  | ^^^^^^^^^^^^^^^^^^^^^
help: Replace with a starred list comprehension
  |
4 | # snapshot: quadratic-list-summation
  - sum([x, y], start=[])
5 + [*sublist for sublist in [x, y]]
6 | # snapshot: quadratic-list-summation
  |
note: This is an unsafe fix and may change runtime behavior


error[RUF017]: Avoid quadratic list summation
 --> src/mdtest_snippet.py:7:1
  |
7 | sum([x, y], [])
  | ^^^^^^^^^^^^^^^
help: Replace with a starred list comprehension
  |
6 | # snapshot: quadratic-list-summation
  - sum([x, y], [])
7 + [*sublist for sublist in [x, y]]
8 | # snapshot: quadratic-list-summation
  |
note: This is an unsafe fix and may change runtime behavior
```

The same replacement applies when the lists are written inline.

```py
# snapshot: quadratic-list-summation
sum([[1, 2, 3], [4, 5, 6]], start=[])
# snapshot: quadratic-list-summation
sum([[1, 2, 3], [4, 5, 6]], [])
```

```snapshot
error[RUF017]: Avoid quadratic list summation
 --> src/mdtest_snippet.py:9:1
  |
9 | sum([[1, 2, 3], [4, 5, 6]], start=[])
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with a starred list comprehension
   |
8  | # snapshot: quadratic-list-summation
   - sum([[1, 2, 3], [4, 5, 6]], start=[])
9  + [*sublist for sublist in [[1, 2, 3], [4, 5, 6]]]
10 | # snapshot: quadratic-list-summation
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF017]: Avoid quadratic list summation
  --> src/mdtest_snippet.py:11:1
   |
11 | sum([[1, 2, 3], [4, 5, 6]], [])
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with a starred list comprehension
   |
10 | # snapshot: quadratic-list-summation
   - sum([[1, 2, 3], [4, 5, 6]], [])
11 + [*sublist for sublist in [[1, 2, 3], [4, 5, 6]]]
12 | # snapshot: quadratic-list-summation
   |
note: This is an unsafe fix and may change runtime behavior
```

The original call may span multiple lines.

```py
# snapshot: quadratic-list-summation
sum([[1, 2, 3], [4, 5, 6]],
    [])
```

```snapshot
error[RUF017]: Avoid quadratic list summation
  --> src/mdtest_snippet.py:13:1
   |
13 | / sum([[1, 2, 3], [4, 5, 6]],
14 | |     [])
   | |_______^
help: Replace with a starred list comprehension
   |
12 | # snapshot: quadratic-list-summation
   - sum([[1, 2, 3], [4, 5, 6]],
   -     [])
13 + [*sublist for sublist in [[1, 2, 3], [4, 5, 6]]]
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A call without an explicit empty-list start is not reported.

```py

sum([x, y])
sum([[1, 2, 3], [4, 5, 6]])

```

Existing imports inside the function are unaffected
([#7059](https://github.com/astral-sh/ruff/issues/7059)).

```py

def func():
    import functools, operator

    # snapshot: quadratic-list-summation
    sum([x, y], [])
```

```snapshot
error[RUF017]: Avoid quadratic list summation
  --> src/mdtest_snippet.py:24:5
   |
24 |     sum([x, y], [])
   |     ^^^^^^^^^^^^^^^
help: Replace with a starred list comprehension
   |
23 |     # snapshot: quadratic-list-summation
   -     sum([x, y], [])
24 +     [*sublist for sublist in [x, y]]
25 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The fix retains a generator expression used inside a function
([#7718](https://github.com/astral-sh/ruff/issues/7718)).

```py


def func():
    # snapshot: quadratic-list-summation
    sum((factor.dims for factor in bases), [])

```

```snapshot
error[RUF017]: Avoid quadratic list summation
  --> src/mdtest_snippet.py:29:5
   |
29 |     sum((factor.dims for factor in bases), [])
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with a starred list comprehension
   |
28 |     # snapshot: quadratic-list-summation
   -     sum((factor.dims for factor in bases), [])
29 +     [*sublist for sublist in (factor.dims for factor in bases)]
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Python 3.15 generator input

```toml
target-version = "py315"
lint.select = ["RUF017"]
```

<!-- fmt:off -->

On Python 3.15, summing generated lists is replaced by an unpacking comprehension. The fix is
unsafe.

```py
# snapshot: quadratic-list-summation
sum((factor.dims for factor in bases), [])

```

```snapshot
error[RUF017]: Avoid quadratic list summation
 --> src/mdtest_snippet.py:2:1
  |
2 | sum((factor.dims for factor in bases), [])
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with a starred list comprehension
  |
1 | # snapshot: quadratic-list-summation
  - sum((factor.dims for factor in bases), [])
2 + [*sublist for sublist in (factor.dims for factor in bases)]
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
