# `useless-return` (`PLR1711`)

```toml
target-version = "py315"
lint.select = ["PLR1711"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Implicit return values

<!-- fmt:off -->

A final `return None` can be removed when the function already returns `None` implicitly. The safe
fix preserves a trailing comment.

```py
import sys


def print_python_version():
    print(sys.version)
    # snapshot: useless-return
    return None  # [useless-return]


```

```snapshot
error[PLR1711]: Useless `return` statement at end of function
 --> src/mdtest_snippet.py:7:5
  |
7 |     return None  # [useless-return]
  |     ^^^^^^^^^^^
help: Remove useless `return` statement
  |
6 |     # snapshot: useless-return
  -     return None  # [useless-return]
7 +     # [useless-return]
8 |
  |
```

The same deletion applies to a method.

```py
class SomeClass:
    def print_python_version(self):
        print(sys.version)
        # snapshot: useless-return
        return None  # [useless-return]


```

```snapshot
error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:14:9
   |
14 |         return None  # [useless-return]
   |         ^^^^^^^^^^^
help: Remove useless `return` statement
   |
13 |         # snapshot: useless-return
   -         return None  # [useless-return]
14 +         # [useless-return]
15 |
   |
```

Early returns, a conditional return, and a function whose only statement after its docstring is its
return are accepted.

```py
def print_python_version():
    if 2 * 2 == 4:
        return
    print(sys.version)


def print_python_version():
    if 2 * 2 == 4:
        return None
    return


def print_python_version():
    if 2 * 2 == 4:
        return None


def print_python_version():
    """This function returns None."""
    return None


```

A docstring followed by other body statements does not prevent removal of a redundant final return.

```py
def print_python_version():
    """This function returns None."""
    print(sys.version)
    # snapshot: useless-return
    return None  # [useless-return]


```

```snapshot
error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:43:5
   |
43 |     return None  # [useless-return]
   |     ^^^^^^^^^^^
help: Remove useless `return` statement
   |
42 |     # snapshot: useless-return
   -     return None  # [useless-return]
43 +     # [useless-return]
44 |
   |
```

A return annotation admitting other values prevents this check; an explicit `None` return annotation
does not.

```py
class BaseCache:
    def get(self, key: str) -> str | None:
        print(f"{key} not found")
        return None

    def get(self, key: str) -> None:
        print(f"{key} not found")
        # snapshot: useless-return
        return None


```

```snapshot
error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:54:9
   |
54 |         return None
   |         ^^^^^^^^^^^
help: Remove useless `return` statement
   |
53 |         # snapshot: useless-return
   -         return None
54 |
   |
```

Trailing comments survive removal from both functions and methods
([#28861](https://github.com/astral-sh/ruff/issues/28861)).

```py
def print_python_version():
    print(sys.version)

    # snapshot: useless-return
    return  # trailing comment is preserved


class SomeClass:
    def print_python_version(self):
        print(sys.version)
        # snapshot: useless-return
        return None  # trailing comment is preserved


```

```snapshot
error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:61:5
   |
61 |     return  # trailing comment is preserved
   |     ^^^^^^
help: Remove useless `return` statement
   |
60 |     # snapshot: useless-return
   -     return  # trailing comment is preserved
61 +     # trailing comment is preserved
62 |
   |


error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:68:9
   |
68 |         return None  # trailing comment is preserved
   |         ^^^^^^^^^^^
help: Remove useless `return` statement
   |
67 |         # snapshot: useless-return
   -         return None  # trailing comment is preserved
68 +         # trailing comment is preserved
69 |
   |
```

Semicolon-separated statements retain comments and any earlier statement on the same line.

```py
def print_python_version():
    print(sys.version)
    # snapshot: useless-return
    return; # comment after a semicolon is preserved


def print_python_version():
    # snapshot: useless-return
    print(sys.version); return  # comment after a same-line `return` is preserved


```

```snapshot
error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:74:5
   |
74 |     return; # comment after a semicolon is preserved
   |     ^^^^^^
help: Remove useless `return` statement
   |
73 |     # snapshot: useless-return
   -     return; # comment after a semicolon is preserved
74 +     # comment after a semicolon is preserved
75 |
   |


error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:79:25
   |
79 |     print(sys.version); return  # comment after a same-line `return` is preserved
   |                         ^^^^^^
help: Remove useless `return` statement
   |
78 |     # snapshot: useless-return
   -     print(sys.version); return  # comment after a same-line `return` is preserved
79 +     print(sys.version); # comment after a same-line `return` is preserved
80 |
   |
```

A comment inside a parenthesized return expression is removed with the return, so that fix is
unsafe.

```py
def print_python_version():
    print(sys.version)
    # snapshot: useless-return
    return (  # comment inside the `return` makes the fix unsafe
        None
    )

```

```snapshot
error[PLR1711]: Useless `return` statement at end of function
  --> src/mdtest_snippet.py:85:5
   |
85 | /     return (  # comment inside the `return` makes the fix unsafe
86 | |         None
87 | |     )
   | |_____^
help: Remove useless `return` statement
   |
84 |     # snapshot: useless-return
   -     return (  # comment inside the `return` makes the fix unsafe
   -         None
   -     )
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
