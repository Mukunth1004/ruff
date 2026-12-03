# `missing-return-annotation-for-special-method` (`ANN204`)

```toml
target-version = "py315"
lint.select = ["ANN204"]
```

## Inferred return annotations

For these standard special methods, Ruff can suggest the conventional return annotation. The fix is
unsafe because adding an annotation can change runtime behavior.

<!-- fmt:off -->

```py
class Foo:
    # snapshot: missing-return-annotation-for-special-method
    def __str__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__str__`
 --> src/mdtest_snippet.py:3:9
  |
3 |     def __str__(self):
  |         ^^^^^^^
help: Add return type annotation: `str`
  |
2 |     # snapshot: missing-return-annotation-for-special-method
  -     def __str__(self):
3 +     def __str__(self) -> str:
4 |         ...
  |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __repr__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__repr__`
 --> src/mdtest_snippet.py:8:9
  |
8 |     def __repr__(self):
  |         ^^^^^^^^
help: Add return type annotation: `str`
  |
7 |     # snapshot: missing-return-annotation-for-special-method
  -     def __repr__(self):
8 +     def __repr__(self) -> str:
9 |         ...
  |
note: This is an unsafe fix and may change runtime behavior
```

Length methods conventionally return `int`.

```py

    # snapshot: missing-return-annotation-for-special-method
    def __len__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__len__`
  --> src/mdtest_snippet.py:13:9
   |
13 |     def __len__(self):
   |         ^^^^^^^
help: Add return type annotation: `int`
   |
12 |     # snapshot: missing-return-annotation-for-special-method
   -     def __len__(self):
13 +     def __len__(self) -> int:
14 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __length_hint__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__length_hint__`
  --> src/mdtest_snippet.py:18:9
   |
18 |     def __length_hint__(self):
   |         ^^^^^^^^^^^^^^^
help: Add return type annotation: `int`
   |
17 |     # snapshot: missing-return-annotation-for-special-method
   -     def __length_hint__(self):
18 +     def __length_hint__(self) -> int:
19 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Initialization and finalization methods conventionally return `None`.

```py

    # snapshot: missing-return-annotation-for-special-method
    def __init__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__init__`
  --> src/mdtest_snippet.py:23:9
   |
23 |     def __init__(self):
   |         ^^^^^^^^
help: Add return type annotation: `None`
   |
22 |     # snapshot: missing-return-annotation-for-special-method
   -     def __init__(self):
23 +     def __init__(self) -> None:
24 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __del__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__del__`
  --> src/mdtest_snippet.py:28:9
   |
28 |     def __del__(self):
   |         ^^^^^^^
help: Add return type annotation: `None`
   |
27 |     # snapshot: missing-return-annotation-for-special-method
   -     def __del__(self):
28 +     def __del__(self) -> None:
29 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Boolean, byte conversion, formatting, and membership methods return `bool`, `bytes`, or `str` as
appropriate.

```py

    # snapshot: missing-return-annotation-for-special-method
    def __bool__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__bool__`
  --> src/mdtest_snippet.py:33:9
   |
33 |     def __bool__(self):
   |         ^^^^^^^^
help: Add return type annotation: `bool`
   |
32 |     # snapshot: missing-return-annotation-for-special-method
   -     def __bool__(self):
33 +     def __bool__(self) -> bool:
34 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __bytes__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__bytes__`
  --> src/mdtest_snippet.py:38:9
   |
38 |     def __bytes__(self):
   |         ^^^^^^^^^
help: Add return type annotation: `bytes`
   |
37 |     # snapshot: missing-return-annotation-for-special-method
   -     def __bytes__(self):
38 +     def __bytes__(self) -> bytes:
39 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __format__(self, format_spec):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__format__`
  --> src/mdtest_snippet.py:43:9
   |
43 |     def __format__(self, format_spec):
   |         ^^^^^^^^^^
help: Add return type annotation: `str`
   |
42 |     # snapshot: missing-return-annotation-for-special-method
   -     def __format__(self, format_spec):
43 +     def __format__(self, format_spec) -> str:
44 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __contains__(self, item):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__contains__`
  --> src/mdtest_snippet.py:48:9
   |
48 |     def __contains__(self, item):
   |         ^^^^^^^^^^^^
help: Add return type annotation: `bool`
   |
47 |     # snapshot: missing-return-annotation-for-special-method
   -     def __contains__(self, item):
48 +     def __contains__(self, item) -> bool:
49 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Numeric conversion methods use the corresponding numeric type; `__index__` returns `int`.

```py

    # snapshot: missing-return-annotation-for-special-method
    def __complex__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__complex__`
  --> src/mdtest_snippet.py:53:9
   |
53 |     def __complex__(self):
   |         ^^^^^^^^^^^
help: Add return type annotation: `complex`
   |
52 |     # snapshot: missing-return-annotation-for-special-method
   -     def __complex__(self):
53 +     def __complex__(self) -> complex:
54 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __int__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__int__`
  --> src/mdtest_snippet.py:58:9
   |
58 |     def __int__(self):
   |         ^^^^^^^
help: Add return type annotation: `int`
   |
57 |     # snapshot: missing-return-annotation-for-special-method
   -     def __int__(self):
58 +     def __int__(self) -> int:
59 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __float__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__float__`
  --> src/mdtest_snippet.py:63:9
   |
63 |     def __float__(self):
   |         ^^^^^^^^^
help: Add return type annotation: `float`
   |
62 |     # snapshot: missing-return-annotation-for-special-method
   -     def __float__(self):
63 +     def __float__(self) -> float:
64 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

    # snapshot: missing-return-annotation-for-special-method
    def __index__(self):
        ...

```

```snapshot
error[ANN204]: Missing return type annotation for special method `__index__`
  --> src/mdtest_snippet.py:68:9
   |
68 |     def __index__(self):
   |         ^^^^^^^^^
help: Add return type annotation: `int`
   |
67 |     # snapshot: missing-return-annotation-for-special-method
   -     def __index__(self):
68 +     def __index__(self) -> int:
69 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
