# `unused-variable-unpacking` (`F841`)

## Unpacking and chained assignments

```toml
target-version = "py315"
lint.select = ["F841"]
```

<!-- fmt:off -->

Unpacking a value whose contents Ruff cannot determine is accepted. When the right-hand side is
an explicit tuple literal, unused targets are instead renamed with an underscore.

```py
def f(tup):
    x, y = tup


def f():
    # snapshot: unused-variable
    # snapshot: unused-variable
    x, y = 1, 2  # this triggers F841 as it's just a simple assignment where unpacking isn't needed


```

```snapshot
error[F841]: Local variable `x` is assigned to but never used
 --> src/mdtest_snippet.py:8:5
  |
8 |     x, y = 1, 2  # this triggers F841 as it's just a simple assignment where unpacking isn't needed
  |     ^
help: Remove assignment to unused variable `x`
  |
7 |     # snapshot: unused-variable
  -     x, y = 1, 2  # this triggers F841 as it's just a simple assignment where unpacking isn't needed
8 +     _x, y = 1, 2  # this triggers F841 as it's just a simple assignment where unpacking isn't needed
9 |
  |
note: This is an unsafe fix and may change runtime behavior


error[F841]: Local variable `y` is assigned to but never used
 --> src/mdtest_snippet.py:8:8
  |
8 |     x, y = 1, 2  # this triggers F841 as it's just a simple assignment where unpacking isn't needed
  |        ^
help: Remove assignment to unused variable `y`
  |
7 |     # snapshot: unused-variable
  -     x, y = 1, 2  # this triggers F841 as it's just a simple assignment where unpacking isn't needed
8 +     x, _y = 1, 2  # this triggers F841 as it's just a simple assignment where unpacking isn't needed
9 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Reading selected unpacked targets and the chained assignment name is accepted. An unused chained
name can be removed from either assignment position.

```py
def f():
    (x, y) = coords = 1, 2
    if x > 1:
        print(coords)


def f():
    # snapshot: unused-variable
    (x, y) = coords = 1, 2


def f():
    # snapshot: unused-variable
    coords = (x, y) = 1, 2


```

```snapshot
error[F841]: Local variable `coords` is assigned to but never used
  --> src/mdtest_snippet.py:19:14
   |
19 |     (x, y) = coords = 1, 2
   |              ^^^^^^
help: Remove assignment to unused variable `coords`
   |
18 |     # snapshot: unused-variable
   -     (x, y) = coords = 1, 2
19 +     (x, y) = 1, 2
20 |
   |
note: This is an unsafe fix and may change runtime behavior


error[F841]: Local variable `coords` is assigned to but never used
  --> src/mdtest_snippet.py:24:5
   |
24 |     coords = (x, y) = 1, 2
   |     ^^^^^^
help: Remove assignment to unused variable `coords`
   |
23 |     # snapshot: unused-variable
   -     coords = (x, y) = 1, 2
24 +     (x, y) = 1, 2
25 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Each unused target in two destructuring assignments has its own unsafe rename.

```py
def f():
    # snapshot: unused-variable
    # snapshot: unused-variable
    # snapshot: unused-variable
    # snapshot: unused-variable
    (a, b) = (x, y) = 1, 2  # this triggers F841 on everything

```

```snapshot
error[F841]: Local variable `a` is assigned to but never used
  --> src/mdtest_snippet.py:32:6
   |
32 |     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
   |      ^
help: Remove assignment to unused variable `a`
   |
31 |     # snapshot: unused-variable
   -     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
32 +     (_a, b) = (x, y) = 1, 2  # this triggers F841 on everything
   |
note: This is an unsafe fix and may change runtime behavior


error[F841]: Local variable `b` is assigned to but never used
  --> src/mdtest_snippet.py:32:9
   |
32 |     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
   |         ^
help: Remove assignment to unused variable `b`
   |
31 |     # snapshot: unused-variable
   -     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
32 +     (a, _b) = (x, y) = 1, 2  # this triggers F841 on everything
   |
note: This is an unsafe fix and may change runtime behavior


error[F841]: Local variable `x` is assigned to but never used
  --> src/mdtest_snippet.py:32:15
   |
32 |     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
   |               ^
help: Remove assignment to unused variable `x`
   |
31 |     # snapshot: unused-variable
   -     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
32 +     (a, b) = (_x, y) = 1, 2  # this triggers F841 on everything
   |
note: This is an unsafe fix and may change runtime behavior


error[F841]: Local variable `y` is assigned to but never used
  --> src/mdtest_snippet.py:32:18
   |
32 |     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
   |                  ^
help: Remove assignment to unused variable `y`
   |
31 |     # snapshot: unused-variable
   -     (a, b) = (x, y) = 1, 2  # this triggers F841 on everything
32 +     (a, b) = (x, _y) = 1, 2  # this triggers F841 on everything
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

<!-- fmt:off -->

## Slice indexes and local type aliases

```toml
target-version = "py315"
lint.select = ["F841"]
```

Using a local variable in a slice index and using a local alias in an annotation both count as uses
(regressions for [#1552](https://github.com/astral-sh/ruff/issues/1552) and
[#2603](https://github.com/astral-sh/ruff/issues/2603)).

```py
from __future__ import annotations


def f():
    x = 0
    list()[x:]


def f():
    KeyTupleT = tuple[str, ...]

    keys_checked: set[KeyTupleT] = set()
    return keys_checked

```

## Binding behavior with all Pyflakes rules enabled

```toml
target-version = "py315"
lint.select = ["F"]
```

### Builtin after an exception target

The exception target `len` is unused. After the handler, `len` resolves to the built-in function;
Ruff safely removes the unused target.

```py

try:
    pass
# snapshot: unused-variable
except Exception as len:
    pass

print(len)

```

```snapshot
error[F841]: Local variable `len` is assigned to but never used
 --> src/mdtest_snippet.py:5:21
  |
5 | except Exception as len:
  |                     ^^^
help: Remove assignment to unused variable `len`
  |
4 | # snapshot: unused-variable
  - except Exception as len:
5 + except Exception:
6 |     pass
  |
```

### Class implicit __qualname__

A class’s implicit `__qualname__` does not use a local assignment in the enclosing function.

```py

def f():
    # snapshot: unused-variable
    __qualname__ = 1

    class Foo:
        __qualname__

```

```snapshot
error[F841]: Local variable `__qualname__` is assigned to but never used
 --> src/mdtest_snippet.py:4:5
  |
4 |     __qualname__ = 1
  |     ^^^^^^^^^^^^
help: Remove assignment to unused variable `__qualname__`
  |
3 |     # snapshot: unused-variable
  -     __qualname__ = 1
4 |
  |
note: This is an unsafe fix and may change runtime behavior
```

TODO: Report unused starred unpacking targets in preview mode.

### Starred final target

In stable mode, destructuring an arbitrary iterable does not report its starred target as unused.

```py

def f():
    a, *b = range(10)

```

### Parenthesized starred first target

The same rule applies to a starred first target inside parenthesized unpacking.

```py

def f():
    (*a, b) = range(10)

```

### Starred middle target in a list

A starred middle target in list unpacking is accepted too.

```py

def f():
    [a, *b, c] = range(10)

```

### Assignment after a bare annotation

A bare annotation does not make the subsequent assignment used.

```py

def f():
    x: int
    # snapshot: unused-variable
    x = 3

```

```snapshot
error[F841]: Local variable `x` is assigned to but never used
 --> src/mdtest_snippet.py:5:5
  |
5 |     x = 3
  |     ^
help: Remove assignment to unused variable `x`
  |
4 |     # snapshot: unused-variable
  -     x = 3
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
