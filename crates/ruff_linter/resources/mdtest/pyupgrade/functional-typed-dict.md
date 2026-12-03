# `functional-typed-dict` (`UP013`)

```toml
target-version = "py315"
lint.select = ["UP013"]
```

## Class keywords

The conversion preserves `closed` as a class keyword.

```py
from typing import TypedDict

Closed = TypedDict("Closed", {}, closed=True)  # snapshot: functional-typed-dict
```

```snapshot
error[UP013]: Convert `Closed` from `TypedDict` functional to class syntax
 --> src/mdtest_snippet.py:3:1
  |
3 | Closed = TypedDict("Closed", {}, closed=True)  # snapshot: functional-typed-dict
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `Closed` to class syntax
  |
2 |
  - Closed = TypedDict("Closed", {}, closed=True)  # snapshot: functional-typed-dict
3 + class Closed(TypedDict, closed=True):
4 +     pass  # snapshot: functional-typed-dict
5 | ExtraItems = TypedDict("ExtraItems", {}, extra_items=str)  # snapshot: functional-typed-dict
  |
```

The conversion also preserves `extra_items` as a class keyword.

```py
ExtraItems = TypedDict("ExtraItems", {}, extra_items=str)  # snapshot: functional-typed-dict
```

```snapshot
error[UP013]: Convert `ExtraItems` from `TypedDict` functional to class syntax
 --> src/mdtest_snippet.py:4:1
  |
4 | ExtraItems = TypedDict("ExtraItems", {}, extra_items=str)  # snapshot: functional-typed-dict
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `ExtraItems` to class syntax
  |
3 | Closed = TypedDict("Closed", {}, closed=True)  # snapshot: functional-typed-dict
  - ExtraItems = TypedDict("ExtraItems", {}, extra_items=str)  # snapshot: functional-typed-dict
4 + class ExtraItems(TypedDict, extra_items=str):
5 +     pass  # snapshot: functional-typed-dict
  |
```

## Functional forms and fields

Ruff converts supported functional `TypedDict` declarations into class definitions. Ordinary
conversions are safe; a conversion that removes a comment is unsafe.

<!-- fmt:off -->

```py
from typing import TypedDict, NotRequired, Literal
import typing

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", {"a": int, "b": str})
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
 --> src/mdtest_snippet.py:5:1
  |
5 | MyType = TypedDict("MyType", {"a": int, "b": str})
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
  |
4 | # snapshot: functional-typed-dict
  - MyType = TypedDict("MyType", {"a": int, "b": str})
5 + class MyType(TypedDict):
6 +     a: int
7 +     b: str
8 |
  |
```

Field definitions can be supplied by a `dict` call or as keyword arguments.

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", dict(a=int, b=str))
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
 --> src/mdtest_snippet.py:8:1
  |
8 | MyType = TypedDict("MyType", dict(a=int, b=str))
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
7  | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", dict(a=int, b=str))
8  + class MyType(TypedDict):
9  +     a: int
10 +     b: str
11 |
   |
```

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", a=int, b=str)
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:11:1
   |
11 | MyType = TypedDict("MyType", a=int, b=str)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
10 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", a=int, b=str)
11 + class MyType(TypedDict):
12 +     a: int
13 +     b: str
14 |
   |
```

A declaration with no fields produces an empty class body.

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType")
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:14:1
   |
14 | MyType = TypedDict("MyType")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
13 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType")
14 + class MyType(TypedDict):
15 +     pass
16 |
   |
```

String annotations retain their spelling in the generated class.

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", {"a": "hello"})
# snapshot: functional-typed-dict
MyType = TypedDict("MyType", a="hello")
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:17:1
   |
17 | MyType = TypedDict("MyType", {"a": "hello"})
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
16 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", {"a": "hello"})
17 + class MyType(TypedDict):
18 +     a: "hello"
19 | # snapshot: functional-typed-dict
   |


error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:19:1
   |
19 | MyType = TypedDict("MyType", a="hello")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
18 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", a="hello")
19 + class MyType(TypedDict):
20 +     a: "hello"
21 |
   |
```

`NotRequired` remains in the field annotation.

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", {"a": NotRequired[dict]})
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:22:1
   |
22 | MyType = TypedDict("MyType", {"a": NotRequired[dict]})
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
21 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", {"a": NotRequired[dict]})
22 + class MyType(TypedDict):
23 +     a: NotRequired[dict]
24 |
   |
```

The `total` option becomes a class keyword.

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", {"x": int, "y": int}, total=False)
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:25:1
   |
25 | MyType = TypedDict("MyType", {"x": int, "y": int}, total=False)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
24 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", {"x": int, "y": int}, total=False)
25 + class MyType(TypedDict, total=False):
26 +     x: int
27 +     y: int
28 |
   |
```

`Literal` annotations remain intact too.

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", {"key": Literal["value"]})
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:28:1
   |
28 | MyType = TypedDict("MyType", {"key": Literal["value"]})
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
27 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", {"key": Literal["value"]})
28 + class MyType(TypedDict):
29 +     key: Literal["value"]
30 |
   |
```

A qualified `typing.TypedDict` reference is preserved in the class base.

```py

# snapshot: functional-typed-dict
MyType = typing.TypedDict("MyType", {"key": int})
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:31:1
   |
31 | MyType = typing.TypedDict("MyType", {"key": int})
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
30 | # snapshot: functional-typed-dict
   - MyType = typing.TypedDict("MyType", {"key": int})
31 + class MyType(typing.TypedDict):
32 +     key: int
33 |
   |
```

Invalid field identifiers and unpacked fields are not converted.

```py

MyType = TypedDict("MyType", {"in": int, "x-y": int})

c = {"c": float}
MyType = TypedDict("MyType", {"a": int, "b": str, **c})
```

Empty dictionary displays and calls also produce an empty class body.

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", {})
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:39:1
   |
39 | MyType = TypedDict("MyType", {})
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
38 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", {})
39 + class MyType(TypedDict):
40 +     pass
41 |
   |
```

```py

# snapshot: functional-typed-dict
MyType = TypedDict("MyType", dict())
```

```snapshot
error[UP013]: Convert `MyType` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:42:1
   |
42 | MyType = TypedDict("MyType", dict())
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert `MyType` to class syntax
   |
41 | # snapshot: functional-typed-dict
   - MyType = TypedDict("MyType", dict())
42 + class MyType(TypedDict):
43 +     pass
44 |
   |
```

An inline comment within the field dictionary is discarded, making this fix unsafe.

```py

# snapshot: functional-typed-dict
X = TypedDict("X", {
    "some_config": int,  # important
})
```

```snapshot
error[UP013]: Convert `X` from `TypedDict` functional to class syntax
  --> src/mdtest_snippet.py:45:1
   |
45 | / X = TypedDict("X", {
46 | |     "some_config": int,  # important
47 | | })
   | |__^
help: Convert `X` to class syntax
   |
44 | # snapshot: functional-typed-dict
   - X = TypedDict("X", {
   -     "some_config": int,  # important
   - })
45 + class X(TypedDict):
46 +     some_config: int
47 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Private and dunder field names are not converted.

```py

WithPrivate = TypedDict("WithPrivate", {"__x": int})

WithDunder = TypedDict("WithDunder", {"__x__": int})

```

<!-- fmt:on -->
