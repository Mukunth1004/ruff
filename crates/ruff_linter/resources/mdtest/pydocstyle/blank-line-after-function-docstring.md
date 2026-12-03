# `blank-line-after-function-docstring` (`D202`)

```toml
target-version = "py315"
lint.select = ["D202"]
lint.pydocstyle.ignore-decorators = ["functools.wraps"]
lint.pydocstyle.property-decorators = ["gi.repository.GObject.Property"]
```

## Nested functions and comments

<!-- fmt:off -->

A nested function may follow a docstring immediately or after one blank line.

```py
"""Test: blank-line-after-function-docstring special-cases around comment handling."""

# OK
def outer():
    """This is a docstring."""
    def inner():
        return

    return inner


# OK
def outer():
    """This is a docstring."""

    def inner():
        return

    return inner


```

A comment directly before the nested function is also allowed.

```py
# OK
def outer():
    """This is a docstring."""
    # This is a comment.
    def inner():
        return

    return inner


```

One blank line before that comment remains acceptable.

```py
# OK
def outer():
    """This is a docstring."""

    # This is a comment.
    def inner():
        return

    return inner


```

The same exception applies to consecutive comments.

```py
# OK
def outer():
    """This is a docstring."""

    # This is a comment.
    # Followed by another comment.
    def inner():
        return

    return inner


```

Two blank lines before the nested function are removed.

```py
# D202
def outer():
    # snapshot: blank-line-after-function-docstring
    """This is a docstring."""


    def inner():
        return

    return inner


```

```snapshot
error[D202]: No blank lines allowed after function docstring (found 2)
  --> src/mdtest_snippet.py:58:5
   |
58 |     """This is a docstring."""
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove blank line(s) after function docstring
   |
58 |     """This is a docstring."""
   -
   -
59 |     def inner():
   |
```

The fix also removes two blank lines before an intervening comment.

```py
# D202
def outer():
    # snapshot: blank-line-after-function-docstring
    """This is a docstring."""


    # This is a comment.
    def inner():
        return

    return inner


```

```snapshot
error[D202]: No blank lines allowed after function docstring (found 2)
  --> src/mdtest_snippet.py:70:5
   |
70 |     """This is a docstring."""
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove blank line(s) after function docstring
   |
70 |     """This is a docstring."""
   -
   -
71 |     # This is a comment.
   |
```

A blank line before a comment is removed when another blank line separates the comment from the nested function.

```py
# D202
def outer():
    # snapshot: blank-line-after-function-docstring
    """This is a docstring."""

    # This is a comment.

    def inner():
        return

    return inner

```

```snapshot
error[D202]: No blank lines allowed after function docstring (found 1)
  --> src/mdtest_snippet.py:83:5
   |
83 |     """This is a docstring."""
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove blank line(s) after function docstring
   |
83 |     """This is a docstring."""
   -
84 |     # This is a comment.
   |
```

<!-- fmt:on -->
