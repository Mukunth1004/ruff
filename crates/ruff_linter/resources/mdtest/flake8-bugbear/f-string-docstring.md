# `f-string-docstring` (`B021`)

```toml
target-version = "py315"
lint.select = ["B021"]
```

## Module, function and class documentation

Python treats an f-string in docstring position as an expression rather than documentation. Ruff
reports it even when the f-string contains no placeholders.

<!-- fmt:off -->

```py
# snapshot: f-string-docstring
f"""
A module docstring must be a literal string.
An f-string is not stored in __doc__.
"""

```

```snapshot
error[B021]: f-string used as docstring. Python will interpret this as a joined string, rather than a docstring.
 --> src/mdtest_snippet.py:2:1
  |
2 | / f"""
3 | | A module docstring must be a literal string.
4 | | An f-string is not stored in __doc__.
5 | | """
  | |___^
```

<!-- fmt:on -->

A literal string is a docstring; an interpolated f-string at the start of a function or class body
is not.

<!-- fmt:off -->

```py
VARIABLE = "world"


def foo1():
    """hello world!"""


def foo2():
    f"""hello {VARIABLE}!"""  # snapshot: f-string-docstring

```

```snapshot
error[B021]: f-string used as docstring. Python will interpret this as a joined string, rather than a docstring.
  --> src/mdtest_snippet.py:15:5
   |
15 |     f"""hello {VARIABLE}!"""  # snapshot: f-string-docstring
   |     ^^^^^^^^^^^^^^^^^^^^^^^^
```

```py
class bar1:
    """hello world!"""


class bar2:
    f"""hello {VARIABLE}!"""  # snapshot: f-string-docstring

```

```snapshot
error[B021]: f-string used as docstring. Python will interpret this as a joined string, rather than a docstring.
  --> src/mdtest_snippet.py:22:5
   |
22 |     f"""hello {VARIABLE}!"""  # snapshot: f-string-docstring
   |     ^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

The same result holds for other triple-quoted function and class definitions.

<!-- fmt:off -->

```py
def foo1():
    """hello world!"""


def foo2():
    f"""hello {VARIABLE}!"""  # error: [f-string-docstring] "f-string used as docstring. Python will interpret this as a joined string, rather than a docstring."


class bar1:
    """hello world!"""


class bar2:
    f"""hello {VARIABLE}!"""  # error: [f-string-docstring] "f-string used as docstring. Python will interpret this as a joined string, rather than a docstring."

```

<!-- fmt:on -->

Single-quoted strings and f-strings follow the same rule.

<!-- fmt:off -->

```py
def foo1():
    "hello world!"


def foo2():
    f"hello {VARIABLE}!"  # snapshot: f-string-docstring

```

```snapshot
error[B021]: f-string used as docstring. Python will interpret this as a joined string, rather than a docstring.
  --> src/mdtest_snippet.py:44:5
   |
44 |     f"hello {VARIABLE}!"  # snapshot: f-string-docstring
   |     ^^^^^^^^^^^^^^^^^^^^
```

```py
class bar1:
    "hello world!"


class bar2:
    f"hello {VARIABLE}!"  # snapshot: f-string-docstring

```

```snapshot
error[B021]: f-string used as docstring. Python will interpret this as a joined string, rather than a docstring.
  --> src/mdtest_snippet.py:51:5
   |
51 |     f"hello {VARIABLE}!"  # snapshot: f-string-docstring
   |     ^^^^^^^^^^^^^^^^^^^^
```

```py
def foo1():
    "hello world!"


def foo2():
    f"hello {VARIABLE}!"  # error: [f-string-docstring] "f-string used as docstring. Python will interpret this as a joined string, rather than a docstring."


class bar1:
    "hello world!"


class bar2:
    f"hello {VARIABLE}!"  # error: [f-string-docstring] "f-string used as docstring. Python will interpret this as a joined string, rather than a docstring."

```

<!-- fmt:on -->

Only the body’s first statement is checked in this way. Later f-strings, including one passed to
a call, are ordinary expressions.

<!-- fmt:off -->

```py
def baz():
    f"""I'm probably a docstring: {VARIABLE}!"""  # snapshot: f-string-docstring
    print(f"""I'm a normal string""")
    f"""Don't detect me!"""

```

```snapshot
error[B021]: f-string used as docstring. Python will interpret this as a joined string, rather than a docstring.
  --> src/mdtest_snippet.py:69:5
   |
69 |     f"""I'm probably a docstring: {VARIABLE}!"""  # snapshot: f-string-docstring
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->
