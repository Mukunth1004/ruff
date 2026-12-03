# `single-string-slots` (`PLC0205`)

```toml
target-version = "py315"
lint.select = ["PLC0205"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Single-string slot declarations

<!-- fmt:off -->

A string assigned to `__slots__` is reported because the declaration should be a non-string iterable.

```py
class Foo:
    # snapshot: single-string-slots
    __slots__ = "bar"

    def __init__(self, bar):
        self.bar = bar

```

```snapshot
error[PLC0205]: Class `__slots__` should be a non-string iterable
 --> src/mdtest_snippet.py:3:5
  |
3 |     __slots__ = "bar"
  |     ^^^^^^^^^^^^^^^^^
```

An annotated assignment is reported too.

```py

class Foo:
    # snapshot: single-string-slots
    __slots__: str = "bar"

    def __init__(self, bar):
        self.bar = bar

```

```snapshot
error[PLC0205]: Class `__slots__` should be a non-string iterable
  --> src/mdtest_snippet.py:11:5
   |
11 |     __slots__: str = "bar"
   |     ^^^^^^^^^^^^^^^^^^^^^^
```

An f-string is still a single string.

```py

class Foo:
    # snapshot: single-string-slots
    __slots__: str = f"bar"

    def __init__(self, bar):
        self.bar = bar

```

```snapshot
error[PLC0205]: Class `__slots__` should be a non-string iterable
  --> src/mdtest_snippet.py:19:5
   |
19 |     __slots__: str = f"bar"
   |     ^^^^^^^^^^^^^^^^^^^^^^^
```

A one-element tuple is accepted, with or without an annotation.

```py

class Foo:
    __slots__ = ("bar",)

    def __init__(self, bar):
        self.bar = bar


class Foo:
    __slots__: tuple[str, ...] = ("bar",)

    def __init__(self, bar):
        self.bar = bar

```

A template string is a type error that this rule does not diagnose.

```py
class Foo:
    __slots__ = t"bar{baz}"

    def __init__(self, bar):
        self.bar = bar


```

<!-- fmt:on -->
