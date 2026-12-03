# `docstring-summary-without-period` (`D400`)

```toml
target-version = "py315"
lint.select = ["D400"]
lint.pydocstyle.ignore-decorators = ["functools.wraps"]
lint.pydocstyle.property-decorators = ["gi.repository.GObject.Property"]
```

## Summary punctuation

<!-- fmt:off -->

Ruff offers an unsafe fix to add a period to a one-line string summary.

```py
def f():
    # snapshot: docstring-summary-without-period
    "Here's a line without a period"
    ...


```

```snapshot
error[D400]: First line should end with a period
 --> src/mdtest_snippet.py:3:5
  |
3 |     "Here's a line without a period"
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add period
  |
2 |     # snapshot: docstring-summary-without-period
  -     "Here's a line without a period"
3 +     "Here's a line without a period."
4 |     ...
  |
note: This is an unsafe fix and may change runtime behavior
```

The same rule checks triple-quoted summaries.

```py
def f():
    # snapshot: docstring-summary-without-period
    """Here's a line without a period"""
    ...


```

```snapshot
error[D400]: First line should end with a period
 --> src/mdtest_snippet.py:9:5
  |
9 |     """Here's a line without a period"""
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add period
   |
8  |     # snapshot: docstring-summary-without-period
   -     """Here's a line without a period"""
9  +     """Here's a line without a period."""
10 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

For a summary that spans multiple lines, the period is added at the end of the logical summary.

```py
def f():
    # snapshot: docstring-summary-without-period
    """
    Here's a line without a period,
    but here's the next line
    """
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:15:5
   |
15 | /     """
16 | |     Here's a line without a period,
17 | |     but here's the next line
18 | |     """
   | |_______^
help: Add period
   |
16 |     Here's a line without a period,
   -     but here's the next line
17 +     but here's the next line.
18 |     """
   |
note: This is an unsafe fix and may change runtime behavior
```

The closing quotes can follow the summary text.

```py
def f():
    # snapshot: docstring-summary-without-period
    """
    Here's a line without a period,
    but here's the next line"""
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:24:5
   |
24 | /     """
25 | |     Here's a line without a period,
26 | |     but here's the next line"""
   | |_______________________________^
help: Add period
   |
25 |     Here's a line without a period,
   -     but here's the next line"""
26 +     but here's the next line."""
27 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Whitespace before the closing quotes is preserved.

```py
def f():
    # snapshot: docstring-summary-without-period
    """
    Here's a line without a period,
    but here's the next line with trailing space """
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:32:5
   |
32 | /     """
33 | |     Here's a line without a period,
34 | |     but here's the next line with trailing space """
   | |____________________________________________________^
help: Add period
   |
33 |     Here's a line without a period,
   -     but here's the next line with trailing space """
34 +     but here's the next line with trailing space. """
35 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Raw one-line strings use the same punctuation fix.

```py
def f():
    # snapshot: docstring-summary-without-period
    r"Here's a line without a period"
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:40:5
   |
40 |     r"Here's a line without a period"
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add period
   |
39 |     # snapshot: docstring-summary-without-period
   -     r"Here's a line without a period"
40 +     r"Here's a line without a period."
41 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Raw triple-quoted strings are checked too.

```py
def f():
    # snapshot: docstring-summary-without-period
    r"""Here's a line without a period"""
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:46:5
   |
46 |     r"""Here's a line without a period"""
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add period
   |
45 |     # snapshot: docstring-summary-without-period
   -     r"""Here's a line without a period"""
46 +     r"""Here's a line without a period."""
47 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

A raw summary can span lines.

```py
def f():
    # snapshot: docstring-summary-without-period
    r"""
    Here's a line without a period,
    but here's the next line
    """
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:52:5
   |
52 | /     r"""
53 | |     Here's a line without a period,
54 | |     but here's the next line
55 | |     """
   | |_______^
help: Add period
   |
53 |     Here's a line without a period,
   -     but here's the next line
54 +     but here's the next line.
55 |     """
   |
note: This is an unsafe fix and may change runtime behavior
```

A raw docstring may close on the summary line.

```py
def f():
    # snapshot: docstring-summary-without-period
    r"""
    Here's a line without a period,
    but here's the next line"""
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:61:5
   |
61 | /     r"""
62 | |     Here's a line without a period,
63 | |     but here's the next line"""
   | |_______________________________^
help: Add period
   |
62 |     Here's a line without a period,
   -     but here's the next line"""
63 +     but here's the next line."""
64 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Its trailing space remains after the inserted period.

```py
def f():
    # snapshot: docstring-summary-without-period
    r"""
    Here's a line without a period,
    but here's the next line with trailing space """
    ...


```

```snapshot
error[D400]: First line should end with a period
  --> src/mdtest_snippet.py:69:5
   |
69 | /     r"""
70 | |     Here's a line without a period,
71 | |     but here's the next line with trailing space """
   | |____________________________________________________^
help: Add period
   |
70 |     Here's a line without a period,
   -     but here's the next line with trailing space """
71 +     but here's the next line with trailing space. """
72 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Sphinx and Google parameter sections without a summary are accepted.

```py
def f(rounds: list[int], number: int) -> bool:
    """
    :param rounds: list - rounds played.
    :param number: int - round number.
    :return:  bool - was the round played?
    """
    return number in rounds


def f(rounds: list[int], number: int) -> bool:
    """
    Args:
        rounds (list): rounds played.
        number (int): round number.

    Returns:
        bool: was the round played?
    """
    return number in rounds

```

An unrecognized underlined heading such as `My example` is treated as the summary.

```py

def f():
    # snapshot: docstring-summary-without-period
    """
    My example
    ==========

    My example explanation
    """

```

```snapshot
error[D400]: First line should end with a period
   --> src/mdtest_snippet.py:98:5
    |
 98 | /     """
 99 | |     My example
100 | |     ==========
101 | |
102 | |     My example explanation
103 | |     """
    | |_______^
help: Add period
    |
98  |     """
    -     My example
99  +     My example.
100 |     ==========
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
