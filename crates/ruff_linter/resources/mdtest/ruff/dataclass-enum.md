# `dataclass-enum` (`RUF049`)

```toml
target-version = "py315"
lint.select = ["RUF049"]
```

## Dataclass-decorated enums

<!-- fmt:off -->

Ruff reports `@dataclass` on an enum class; a trailing comment is outside the highlighted decorator.

```py
from dataclasses import dataclass
from enum import Enum, Flag, IntEnum, IntFlag, StrEnum, ReprEnum

import attr
import attrs



# snapshot: dataclass-enum
@dataclass
class E(Enum): ...


# snapshot: dataclass-enum
@dataclass  # Foobar
class E(Flag): ...

```

```snapshot
error[RUF049]: An enum class should not be decorated with `@dataclass`
  --> src/mdtest_snippet.py:10:1
   |
10 | @dataclass
   | ^^^^^^^^^^
help: Remove either `@dataclass` or `Enum`


error[RUF049]: An enum class should not be decorated with `@dataclass`
  --> src/mdtest_snippet.py:15:1
   |
15 | @dataclass  # Foobar
   | ^^^^^^^^^^
help: Remove either `@dataclass` or `Enum`
```

Calling the decorator is reported as well, with or without a trailing comment.

```py

# snapshot: dataclass-enum
@dataclass()
class E(IntEnum): ...


# snapshot: dataclass-enum
@dataclass()  # Foobar
class E(IntFlag): ...

```

```snapshot
error[RUF049]: An enum class should not be decorated with `@dataclass`
  --> src/mdtest_snippet.py:20:1
   |
20 | @dataclass()
   | ^^^^^^^^^^^^
help: Remove either `@dataclass` or `Enum`


error[RUF049]: An enum class should not be decorated with `@dataclass`
  --> src/mdtest_snippet.py:25:1
   |
25 | @dataclass()  # Foobar
   | ^^^^^^^^^^^^
help: Remove either `@dataclass` or `Enum`
```

A multiline decorator is highlighted in full, excluding comments after its closing parenthesis.

```py

# snapshot: dataclass-enum
@dataclass(
    frozen=True
)
class E(StrEnum): ...


# snapshot: dataclass-enum
@dataclass(  # Foobar
    frozen=True
)
class E(ReprEnum): ...


# snapshot: dataclass-enum
@dataclass(
    frozen=True
)  # Foobar
class E(Enum): ...


```

```snapshot
error[RUF049]: An enum class should not be decorated with `@dataclass`
  --> src/mdtest_snippet.py:30:1
   |
30 | / @dataclass(
31 | |     frozen=True
32 | | )
   | |_^
help: Remove either `@dataclass` or `Enum`


error[RUF049]: An enum class should not be decorated with `@dataclass`
  --> src/mdtest_snippet.py:37:1
   |
37 | / @dataclass(  # Foobar
38 | |     frozen=True
39 | | )
   | |_^
help: Remove either `@dataclass` or `Enum`


error[RUF049]: An enum class should not be decorated with `@dataclass`
  --> src/mdtest_snippet.py:44:1
   |
44 | / @dataclass(
45 | |     frozen=True
46 | | )  # Foobar
   | |_^
help: Remove either `@dataclass` or `Enum`
```

The `attrs` and `attr` decorators in these examples are accepted.

```py

@attrs.define
class E(Enum): ...


@attrs.frozen
class E(Enum): ...


@attrs.mutable
class E(Enum): ...


@attr.s
class E(Enum): ...

```

<!-- fmt:on -->
