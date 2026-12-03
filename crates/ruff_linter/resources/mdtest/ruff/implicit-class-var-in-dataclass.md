# `implicit-class-var-in-dataclass` (`RUF045`)

```toml
target-version = "py315"
lint.select = ["RUF045"]
lint.preview = true
```

## Assignments in a dataclass

<!-- fmt:off -->

An unannotated public assignment in a dataclass body is reported, with a suggestion to mark class
variables explicitly.

```py
from dataclasses import InitVar, KW_ONLY, MISSING, dataclass, field
from typing import ClassVar


@dataclass
class C:
    # snapshot: implicit-class-var-in-dataclass
    no_annotation = r"foo"
```

```snapshot
error[RUF045]: Assignment without annotation found in dataclass body
 --> src/mdtest_snippet.py:8:5
  |
8 |     no_annotation = r"foo"
  |     ^^^^^^^^^^^^^
help: Use `ClassVar[...]`
```

Assignments to `MISSING` and `field()` are checked as well.

```py
    # error: 5 [implicit-class-var-in-dataclass] "Assignment without annotation found in dataclass body"
    missing = MISSING
    # error: 5 [implicit-class-var-in-dataclass] "Assignment without annotation found in dataclass body"
    field = field()
```

Dunder names and private attributes are accepted.

```py

    __slots__ = ("foo", "bar")
    __radd__ = __add__
    _private_attr = 100

```

Annotated fields and `ClassVar` declarations are accepted.

```py
    with_annotation: str
    with_annotation_and_default: int = 42
    with_annotation_and_field_specifier: bytes = field()

    class_var_no_arguments: ClassVar = 42
    class_var_with_arguments: ClassVar[int] = 42
```

`InitVar`, `KW_ONLY`, and unpacking assignments are accepted too.

```py

    init_var_no_arguments: InitVar = "lorem"
    init_var_with_arguments: InitVar[str] = "ipsum"

    kw_only: KW_ONLY
    tu, ple, [unp, ack, ing] = (0, 1, 2, [3, 4, 5])
    mul, [ti, ple] = (a, ssign), ment =  {1: b"3", "2": 4}, [6j, 5]

```

<!-- fmt:on -->
