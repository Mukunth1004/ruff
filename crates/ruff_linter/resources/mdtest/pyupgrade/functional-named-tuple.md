# `functional-named-tuple` (`UP014`)

```toml
target-version = "py315"
lint.select = ["UP014"]
```

## Functional declarations and fields

Ruff converts supported functional `NamedTuple` declarations into class definitions. The fix is safe
unless it removes a comment.

<!-- fmt:off -->

```py
from typing import NamedTuple
import typing

# snapshot: functional-named-tuple
MyType = NamedTuple("MyType", [("a", int), ("b", tuple[str, ...])])
```

```snapshot
error[UP014]: Convert `MyType` from `NamedTuple` functional to class syntax
 --> src/mdtest_snippet.py:5:1
  |
5 | MyType = NamedTuple("MyType", [("a", int), ("b", tuple[str, ...])])
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
  |
4 | # snapshot: functional-named-tuple
  - MyType = NamedTuple("MyType", [("a", int), ("b", tuple[str, ...])])
5 + class MyType(NamedTuple):
6 +     a: int
7 +     b: tuple[str, ...]
8 |
  |
```

A qualified `typing.NamedTuple` reference remains qualified in the class base.

```py

# snapshot: functional-named-tuple
MyType = typing.NamedTuple("MyType", [("a", int), ("b", str)])
```

```snapshot
error[UP014]: Convert `MyType` from `NamedTuple` functional to class syntax
 --> src/mdtest_snippet.py:8:1
  |
8 | MyType = typing.NamedTuple("MyType", [("a", int), ("b", str)])
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
7  | # snapshot: functional-named-tuple
   - MyType = typing.NamedTuple("MyType", [("a", int), ("b", str)])
8  + class MyType(typing.NamedTuple):
9  +     a: int
10 +     b: str
11 |
   |
```

An invalid field identifier is not converted.

```py

MyType = NamedTuple("MyType", [("x-y", int), ("b", tuple[str, ...])])
```

Omitted and empty field lists generate a class body containing `pass`.

```py

# snapshot: functional-named-tuple
MyType = typing.NamedTuple("MyType")
```

```snapshot
error[UP014]: Convert `MyType` from `NamedTuple` functional to class syntax
  --> src/mdtest_snippet.py:13:1
   |
13 | MyType = typing.NamedTuple("MyType")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
12 | # snapshot: functional-named-tuple
   - MyType = typing.NamedTuple("MyType")
13 + class MyType(typing.NamedTuple):
14 +     pass
15 |
   |
```

```py

# snapshot: functional-named-tuple
MyType = typing.NamedTuple("MyType", [])
```

```snapshot
error[UP014]: Convert `MyType` from `NamedTuple` functional to class syntax
  --> src/mdtest_snippet.py:16:1
   |
16 | MyType = typing.NamedTuple("MyType", [])
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
15 | # snapshot: functional-named-tuple
   - MyType = typing.NamedTuple("MyType", [])
16 + class MyType(typing.NamedTuple):
17 +     pass
18 |
   |
```

Fields can also be supplied as keyword arguments.

```py

# snapshot: functional-named-tuple
MyType = typing.NamedTuple("MyType", a=int, b=tuple[str, ...])
```

```snapshot
error[UP014]: Convert `MyType` from `NamedTuple` functional to class syntax
  --> src/mdtest_snippet.py:19:1
   |
19 | MyType = typing.NamedTuple("MyType", a=int, b=tuple[str, ...])
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
18 | # snapshot: functional-named-tuple
   - MyType = typing.NamedTuple("MyType", a=int, b=tuple[str, ...])
19 + class MyType(typing.NamedTuple):
20 +     a: int
21 +     b: tuple[str, ...]
22 |
   |
```

Unsupported positional and keyword combinations are not converted.

```py

MyType = typing.NamedTuple("MyType", [("a", int)], [("b", str)])
MyType = typing.NamedTuple("MyType", [("a", int)], b=str)
MyType = typing.NamedTuple(typename="MyType", a=int, b=str)
```

A starred annotation in the field list is not converted
([#8402](https://github.com/astral-sh/ruff/issues/8402#issuecomment-1788787357)).

```py

S3File = NamedTuple(
    "S3File",
    [
        ("dataHPK",* str),
    ],
)
```

Removing a comment from the field list makes the fix unsafe.

```py

# snapshot: functional-named-tuple
X = NamedTuple("X", [
    ("some_config", int),  # important
])


```

```snapshot
error[UP014]: Convert `X` from `NamedTuple` functional to class syntax
  --> src/mdtest_snippet.py:33:1
   |
33 | / X = NamedTuple("X", [
34 | |     ("some_config", int),  # important
35 | | ])
   | |__^
help: Convert `X` to class syntax
   |
32 | # snapshot: functional-named-tuple
   - X = NamedTuple("X", [
   -     ("some_config", int),  # important
   - ])
33 + class X(NamedTuple):
34 +     some_config: int
35 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
