# `unnecessary-assign-before-yield` (`RUF070`)

```toml
target-version = "py315"
lint.select = ["RUF070"]
lint.preview = true
```

## Assignment and yield

<!-- fmt:off -->

Ruff reports a local assignment used only by the immediately following `yield`. The unsafe fix
yields the assigned expression directly.

```py
def foo():
    x = 1
    yield x  # snapshot: unnecessary-assign-before-yield

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield` statement
 --> src/mdtest_snippet.py:3:11
  |
3 |     yield x  # snapshot: unnecessary-assign-before-yield
  |           ^
help: Remove unnecessary assignment
  |
1 | def foo():
  -     x = 1
  -     yield x  # snapshot: unnecessary-assign-before-yield
2 +     yield 1
3 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The same check applies to `yield from`.

```py
def foo():
    x = [1, 2, 3]
    yield from x  # snapshot: unnecessary-assign-before-yield

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield from` statement
 --> src/mdtest_snippet.py:7:16
  |
7 |     yield from x  # snapshot: unnecessary-assign-before-yield
  |                ^
help: Remove unnecessary assignment
  |
5 | def foo():
  -     x = [1, 2, 3]
  -     yield from x  # snapshot: unnecessary-assign-before-yield
6 +     yield from [1, 2, 3]
7 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Assignments immediately before a yield are also checked inside loops and conditionals.

```py
def foo():
    for i in range(10):
        x = i * 2
        yield x  # snapshot: unnecessary-assign-before-yield

def foo():
    if True:
        x = 1
        yield x  # snapshot: unnecessary-assign-before-yield

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:12:15
   |
12 |         yield x  # snapshot: unnecessary-assign-before-yield
   |               ^
help: Remove unnecessary assignment
   |
10 |     for i in range(10):
   -         x = i * 2
   -         yield x  # snapshot: unnecessary-assign-before-yield
11 +         yield i * 2
12 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:17:15
   |
17 |         yield x  # snapshot: unnecessary-assign-before-yield
   |               ^
help: Remove unnecessary assignment
   |
15 |     if True:
   -         x = 1
   -         yield x  # snapshot: unnecessary-assign-before-yield
16 +         yield 1
17 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The assignment and yield can share a `with` or `try` body.

```py
def foo():
    with open("foo.txt") as f:
        x = f.read()
        yield x  # snapshot: unnecessary-assign-before-yield

def foo():
    try:
        x = something()
        yield x  # snapshot: unnecessary-assign-before-yield
    except Exception:
        pass

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:22:15
   |
22 |         yield x  # snapshot: unnecessary-assign-before-yield
   |               ^
help: Remove unnecessary assignment
   |
20 |     with open("foo.txt") as f:
   -         x = f.read()
   -         yield x  # snapshot: unnecessary-assign-before-yield
21 +         yield f.read()
22 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:27:15
   |
27 |         yield x  # snapshot: unnecessary-assign-before-yield
   |               ^
help: Remove unnecessary assignment
   |
25 |     try:
   -         x = something()
   -         yield x  # snapshot: unnecessary-assign-before-yield
26 +         yield something()
27 |     except Exception:
   |
note: This is an unsafe fix and may change runtime behavior
```

Call expressions can be yielded directly, including through `yield from`.

```py
def foo():
    x = some_function()
    yield x  # snapshot: unnecessary-assign-before-yield

def foo():
    x = some_generator()
    yield from x  # snapshot: unnecessary-assign-before-yield

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:33:11
   |
33 |     yield x  # snapshot: unnecessary-assign-before-yield
   |           ^
help: Remove unnecessary assignment
   |
31 | def foo():
   -     x = some_function()
   -     yield x  # snapshot: unnecessary-assign-before-yield
32 +     yield some_function()
33 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF070]: Unnecessary assignment to `x` before `yield from` statement
  --> src/mdtest_snippet.py:37:16
   |
37 |     yield from x  # snapshot: unnecessary-assign-before-yield
   |                ^
help: Remove unnecessary assignment
   |
35 | def foo():
   -     x = some_generator()
   -     yield from x  # snapshot: unnecessary-assign-before-yield
36 +     yield from some_generator()
37 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Lambda and assignment expressions retain their original expression syntax.

```py
def foo():
    x = lambda: 1
    yield x  # snapshot: unnecessary-assign-before-yield

def foo():
    x = (y := 1)
    yield x  # snapshot: unnecessary-assign-before-yield

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:41:11
   |
41 |     yield x  # snapshot: unnecessary-assign-before-yield
   |           ^
help: Remove unnecessary assignment
   |
39 | def foo():
   -     x = lambda: 1
   -     yield x  # snapshot: unnecessary-assign-before-yield
40 +     yield lambda: 1
41 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:45:11
   |
45 |     yield x  # snapshot: unnecessary-assign-before-yield
   |           ^
help: Remove unnecessary assignment
   |
43 | def foo():
   -     x = (y := 1)
   -     yield x  # snapshot: unnecessary-assign-before-yield
44 +     yield (y := 1)
45 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The fix formats the yield expression correctly even when the assignment has no space after `=`.

```py
def foo():
    x =1
    yield x  # snapshot: unnecessary-assign-before-yield

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:49:11
   |
49 |     yield x  # snapshot: unnecessary-assign-before-yield
   |           ^
help: Remove unnecessary assignment
   |
47 | def foo():
   -     x =1
   -     yield x  # snapshot: unnecessary-assign-before-yield
48 +     yield 1
49 |
   |
note: This is an unsafe fix and may change runtime behavior
```

An assigned yield expression requires parentheses when it becomes the value of another yield.

```py
def foo():
    x = yield 1
    yield x  # snapshot: unnecessary-assign-before-yield

```

```snapshot
error[RUF070]: Unnecessary assignment to `x` before `yield` statement
  --> src/mdtest_snippet.py:53:11
   |
53 |     yield x  # snapshot: unnecessary-assign-before-yield
   |           ^
help: Remove unnecessary assignment
   |
51 | def foo():
   -     x = yield 1
   -     yield x  # snapshot: unnecessary-assign-before-yield
52 +     yield (yield 1)
53 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Moving a value out of a `with` body changes when the file closes, so this assignment is retained.

```py
def foo():
    with open("foo.txt") as f:
        x = f.read()
    yield x

```

A variable referenced before or after the yield, or yielded more than once, is retained.

```py
def foo():
    x = 1
    yield x
    print(x)

def foo():
    x = 1
    print(x)
    yield x

def foo():
    x = 1
    yield x
    yield x

```

Annotations and `nonlocal` or `global` declarations prevent the rewrite.

```py
def foo():
    x: int
    x = 1
    yield x

def foo():
    x = 0
    def bar():
        nonlocal x
        x = 1
        yield x

def foo():
    global x
    x = 1
    yield x

```

An intervening statement, augmented assignment, or unpacking assignment is not rewritten.

```py
def foo():
    x = 1
    print("hello")
    yield x

def foo():
    x = 1
    x += 1
    yield x

def foo():
    x, y = 1, 2
    yield x

```

Attribute targets, an empty yield, chained assignments, and different yielded names are not
reported.

```py
def foo():
    self.x = 1
    yield self.x

def foo():
    x = 1
    yield

def foo():
    x = y = 1
    yield x

def foo():
    x = 1
    yield y

```

References from a nested function or comprehension also keep the assignment in place.

```py
def foo():
    x = 1
    def inner():
        print(x)
    yield x

def foo():
    x = 1
    _ = [i for i in x]
    yield x

```

Yields of other expressions are accepted, as is a binding referenced by a subsequently defined
function.

```py
def foo():
    yield from [1, 2, 3]

def foo():
    yield 1

def foo():
    x = compute()
    yield x
    def bar():
        return x

def foo():
    x = 1
    yield x + 1

def foo():
    x = [1, 2, 3]
    yield from [1, 2, 3]

```

Annotated assignments and an assignment in a context manager that may suppress an exception are
retained.

```py
def foo():
    x: int = 1
    yield x

import contextlib

def foo():
    x = default()
    with contextlib.suppress(Exception):
        x = something()
    yield x

```

<!-- fmt:on -->
