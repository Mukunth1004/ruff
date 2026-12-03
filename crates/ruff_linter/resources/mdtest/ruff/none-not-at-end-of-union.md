# `none-not-at-end-of-union` (`RUF036`)

```toml
target-version = "py315"
lint.select = ["RUF036"]
```

## Nested union

Ruff reports `None` before another union member. A nested union is diagnosed without a fix.

```py
# snapshot: none-not-at-end-of-union
def func9(x: int | (str | None) | list):
    ...

```

```snapshot
error[RUF036]: `None` not at the end of the type union.
 --> src/mdtest_snippet.py:2:14
  |
2 | def func9(x: int | (str | None) | list):
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Move `None` to the end of the type union
```

## Default argument

The safe fix moves `None` to the end of an argument annotation without changing its default or an
already correctly ordered return annotation.

```py
# snapshot: none-not-at-end-of-union
def func12(io: None | int = None) -> int | None:
    ...

```

```snapshot
error[RUF036]: `None` not at the end of the type union.
 --> src/mdtest_snippet.py:2:16
  |
2 | def func12(io: None | int = None) -> int | None:
  |                ^^^^^^^^^^
help: Move `None` to the end of the type union
  |
1 | # snapshot: none-not-at-end-of-union
  - def func12(io: None | int = None) -> int | None:
2 + def func12(io: int | None = None) -> int | None:
3 |     ...
  |
```

## Token boundaries

Reordering preserves the spacing needed around adjacent `and` or `or` tokens.

<!-- fmt:off -->

```py
# snapshot: none-not-at-end-of-union
def func15(arg: None | (int)and 2):
    ...


# snapshot: none-not-at-end-of-union
def func16(arg: 2 or(None) | int):
    ...

```

```snapshot
error[RUF036]: `None` not at the end of the type union.
 --> src/mdtest_snippet.py:2:17
  |
2 | def func15(arg: None | (int)and 2):
  |                 ^^^^^^^^^^^^
help: Move `None` to the end of the type union
  |
1 | # snapshot: none-not-at-end-of-union
  - def func15(arg: None | (int)and 2):
2 + def func15(arg: int | None and 2):
3 |     ...
  |


error[RUF036]: `None` not at the end of the type union.
 --> src/mdtest_snippet.py:7:21
  |
7 | def func16(arg: 2 or(None) | int):
  |                     ^^^^^^^^^^^^
help: Move `None` to the end of the type union
  |
6 | # snapshot: none-not-at-end-of-union
  - def func16(arg: 2 or(None) | int):
7 + def func16(arg: 2 or int | None):
8 |     ...
  |
```

<!-- fmt:on -->

## Runtime evaluation on Python 3.13

```toml
target-version = "py313"
lint.select = ["RUF036"]
```

<!-- fmt:off -->

Reordering an annotation that is evaluated at runtime is an unsafe fix.

```py

# snapshot: none-not-at-end-of-union
def func(arg: None | int):
    ...

```

```snapshot
error[RUF036]: `None` not at the end of the type union.
 --> src/mdtest_snippet.py:3:15
  |
3 | def func(arg: None | int):
  |               ^^^^^^^^^^
help: Move `None` to the end of the type union
  |
2 | # snapshot: none-not-at-end-of-union
  - def func(arg: None | int):
3 + def func(arg: int | None):
4 |     ...
  |
note: This is an unsafe fix and may change runtime behavior
```

A bitwise expression used as part of a runtime boolean expression is outside this annotation check.

```py
print(None | (int)and 2)

```

<!-- fmt:on -->
