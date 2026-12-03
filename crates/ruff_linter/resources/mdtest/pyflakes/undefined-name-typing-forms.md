# Undefined names in typing forms (`F821`)

```toml
target-version = "py315"
lint.select = ["F821"]
```

<!-- fmt:off -->

## Recognized typing imports

An unrelated `cast` does not interpret its string argument as a type. Both imported and qualified
`typing.cast` resolve their type argument.

```py
from foo import cast

x = cast("Model")

from typing import cast


# snapshot: undefined-name
x = cast("Model", x)


import typing


# error: 18 [undefined-name] "Undefined name `Model`"
x = typing.cast("Model", x)


```

```snapshot
error[F821]: Undefined name `Model`
 --> src/mdtest_snippet.py:9:11
  |
9 | x = cast("Model", x)
  |           ^^^^^
```

Typing aliases also resolve their quoted type arguments.

```py
from typing import Pattern

# snapshot: undefined-name
x = Pattern["Model"]


from typing.re import Match

# error: 12 [undefined-name] "Undefined name `Model`"
x = Match["Model"]

```

```snapshot
error[F821]: Undefined name `Model`
  --> src/mdtest_snippet.py:22:14
   |
22 | x = Pattern["Model"]
   |              ^^^^^
```

## Literal imports

The string arguments here are accepted both for an unrelated `Literal` and for recognized
`typing_extensions.Literal` imports.

```py
from foo import Literal

x: Literal["Model"]

from typing_extensions import Literal


x: Literal["Model"]


import typing_extensions


x: typing_extensions.Literal["Model"]

```

## Typing aliases and qualified imports

Quoted type arguments are resolved through imported aliases and qualified collection types.

```py
from typing import List

# snapshot: undefined-name
_ = List["Model"]


from typing import List as IList

# error: 12 [undefined-name] "Undefined name `Model`"
_ = IList["Model"]


from collections.abc import ItemsView

# error: 16 [undefined-name] "Undefined name `Model`"
_ = ItemsView["Model"]


import collections.abc

# snapshot: undefined-name
_ = collections.abc.ItemsView["Model"]


from collections import abc

# error: 20 [undefined-name] "Undefined name `Model`"
_ = abc.ItemsView["Model"]

```

```snapshot
error[F821]: Undefined name `Model`
 --> src/mdtest_snippet.py:4:11
  |
4 | _ = List["Model"]
  |           ^^^^^


error[F821]: Undefined name `Model`
  --> src/mdtest_snippet.py:22:32
   |
22 | _ = collections.abc.ItemsView["Model"]
   |                                ^^^^^
```

## Quoted nested class name

A quoted nested class name is reported when it has no binding in the enclosing class or module. The
inner class defined in `OuterClass` resolves in that class’s method annotation.

```py
class RandomClass:
    # snapshot: undefined-name
    def random_func(self) -> "InnerClass":
        pass


class OuterClass:
    class InnerClass:
        pass

    def failing_func(self) -> "InnerClass":
        return self.InnerClass()

```

```snapshot
error[F821]: Undefined name `InnerClass`
 --> src/mdtest_snippet.py:3:31
  |
3 |     def random_func(self) -> "InnerClass":
  |                               ^^^^^^^^^^
```

## Nested class names in a stub

The stub reports an unbound bare nested class name while accepting qualified and class-local
references.

```pyi
class RandomClass:
    # snapshot: undefined-name
    def bad_func(self) -> InnerClass: ...
    def good_func(self) -> OuterClass.InnerClass: ...  # Okay

class OuterClass:
    class InnerClass: ...

    def good_func(self) -> InnerClass: ...  # Okay

```

```snapshot
error[F821]: Undefined name `InnerClass`
 --> src/mdtest_snippet.pyi:3:27
  |
3 |     def bad_func(self) -> InnerClass: ...
  |                           ^^^^^^^^^^
```

## Mypy extension argument types

`DefaultNamedArg` treats its type argument as a type whether it is positional or supplied as
`type=`. The separate name argument remains an ordinary string.

```py
from mypy_extensions import DefaultNamedArg

_ = DefaultNamedArg(bool | None, name="some_prop_name")
_ = DefaultNamedArg(type=bool | None, name="some_prop_name")
_ = DefaultNamedArg(bool | None, "some_prop_name")

# snapshot: undefined-name
_ = DefaultNamedArg("Undefined", name="some_prop_name")
# snapshot: undefined-name
_ = DefaultNamedArg(type="Undefined", name="some_prop_name")
# error: 22 [undefined-name] "Undefined name `Undefined`"
_ = DefaultNamedArg("Undefined", "some_prop_name")

```

```snapshot
error[F821]: Undefined name `Undefined`
 --> src/mdtest_snippet.py:8:22
  |
8 | _ = DefaultNamedArg("Undefined", name="some_prop_name")
  |                      ^^^^^^^^^


error[F821]: Undefined name `Undefined`
  --> src/mdtest_snippet.py:10:27
   |
10 | _ = DefaultNamedArg(type="Undefined", name="some_prop_name")
   |                           ^^^^^^^^^
```

## Class name in a stub return annotation

A class method’s return annotation can refer to its enclosing class.

```pyi
class Pool:
    @classmethod
    def create(cls) -> Pool: ...

```

## ForwardRef and TypeVar arguments

These `ForwardRef` calls are accepted, while a quoted `TypeVar` constraint with an unresolved type
name is reported.

```py
from typing import ForwardRef, TypeVar

X = ForwardRef("List[int]")
Y: ForwardRef("List[int]")

# snapshot: undefined-name
Z = TypeVar("X", "List[int]", "int")

```

```snapshot
error[F821]: Undefined name `List`
 --> src/mdtest_snippet.py:7:19
  |
7 | Z = TypeVar("X", "List[int]", "int")
  |                   ^^^^
```

## Formatted annotation argument

An f-string used as a type argument is not treated as a quoted forward-reference expression.

```py
from typing import List

x = 1

x: List[f"i{x}nt"] = []

```

## Formatted annotation with postponed evaluation

The same f-string argument is accepted with postponed annotations.

```py
from __future__ import annotations

from typing import List

x = 1

x: List[f"i{x}nt"] = []

```

## Literal value with postponed annotations

A string in `Literal` remains a value under postponed annotations.

```py
from __future__ import annotations

from typing import Literal, Final

from typing_extensions import assert_type

CONSTANT: Final = "ns"

assert_type(CONSTANT, Literal["ns"])

```

## Lazy type alias bound

A type alias can resolve an import declared later, but its type-parameter bound is reported when the
bound name is missing.

```py
# snapshot: undefined-name
type RecordCallback[R: Record] = Callable[[R], None]

from collections.abc import Callable

```

```snapshot
error[F821]: Undefined name `Record`
 --> src/mdtest_snippet.py:2:24
  |
2 | type RecordCallback[R: Record] = Callable[[R], None]
  |                        ^^^^^^
```

## NamedTuple field forms

`NamedTuple` accepts keyword, dictionary-unpacking, and pair-list forms without interpreting field
names as type references.

```py
import typing

User = typing.NamedTuple('User', **{'name': str, 'password': bytes})
User = typing.NamedTuple('User', name=str, password=bytes)
User = typing.NamedTuple('User', [('name', str), ('password', bytes)])

```

## Forward references on a runtime-evaluated base

```toml
target-version = "py315"
lint.select = ["F821"]
lint.flake8-type-checking.runtime-evaluated-base-classes = { "pydantic.BaseModel" = "required", "sqlalchemy.orm.DeclarativeBase" = "required" }
```

With postponed annotations, a configured runtime-evaluated class can refer to another class defined
later in the module.

```py
from __future__ import annotations

from sqlalchemy.orm import DeclarativeBase, Mapped


class Base(DeclarativeBase):
    some_mapping: Mapped[list[Bar]] | None = None  # Should not trigger F821 (resolveable forward reference)
    simplified: list[Bar] | None = None  # Should not trigger F821 (resolveable forward reference)


class Bar:
    pass

```

## Nested TypedDict annotations

Regression for <https://github.com/astral-sh/ruff/issues/10812>. Dictionary keys are field names,
while the values contain type expressions.

```py
from typing import Annotated, Literal, TypedDict


single: TypedDict[{"foo": int}]

```

Quoted names are resolved even inside nested lists and `TypedDict` values.

```py
multiple: TypedDict[{
    "bar": str,
    # snapshot: undefined-name
    "baz": list["qux"],
}]

nested: TypedDict[
    "lorem": TypedDict[{
        # snapshot: undefined-name
        "ipsum": "dolor"
    }],
    "sit": Literal["amet"]
]

```

```snapshot
error[F821]: Undefined name `qux`
 --> src/mdtest_snippet.py:9:18
  |
9 |     "baz": list["qux"],
  |                  ^^^


error[F821]: Undefined name `dolor`
  --> src/mdtest_snippet.py:15:19
   |
15 |         "ipsum": "dolor"
   |                   ^^^^^
```

`Annotated` resolves its type argument rather than its metadata. Unpacked nested dictionaries also
resolve their type expressions and names.

```py
unpack: TypedDict[{
    # snapshot: undefined-name
    "consectetur": Annotated["adipiscing", "elit"]
    # snapshot: undefined-name
    # snapshot: undefined-name
    **{"sed do": str, int: "eiusmod", **tempor}
}]

```

```snapshot
error[F821]: Undefined name `adipiscing`
  --> src/mdtest_snippet.py:22:31
   |
22 |     "consectetur": Annotated["adipiscing", "elit"]
   |                               ^^^^^^^^^^


error[F821]: Undefined name `eiusmod`
  --> src/mdtest_snippet.py:25:29
   |
25 |     **{"sed do": str, int: "eiusmod", **tempor}
   |                             ^^^^^^^


error[F821]: Undefined name `tempor`
  --> src/mdtest_snippet.py:25:41
   |
25 |     **{"sed do": str, int: "eiusmod", **tempor}
   |                                         ^^^^^^
```

## Forward TypeVar bounds and defaults in a stub

A stub can refer to a later class in a `TypeVar` bound and default.

```pyi
from typing import TypeVar

# Forward references are okay for both `bound` and `default` in a stub file
_P = TypeVar("_P", bound=X, default=X)

class X: ...

```

<!-- fmt:on -->
