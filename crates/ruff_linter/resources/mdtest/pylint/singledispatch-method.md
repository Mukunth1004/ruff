# `singledispatch-method` (`PLE1519`)

```toml
target-version = "py315"
lint.select = ["PLE1519"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Dispatch decorators on methods

<!-- fmt:off -->

`@singledispatch` is valid on a module-level function.

```py
from functools import singledispatch, singledispatchmethod


@singledispatch
def convert_position(position):
    pass


```

On a class method, Ruff offers an unsafe replacement with `@singledispatchmethod`.

```py
class Board:
    # snapshot: singledispatch-method
    @singledispatch  # [singledispatch-method]
    @classmethod
    def convert_position(cls, position):
        pass

```

```snapshot
error[PLE1519]: `@singledispatch` decorator should not be used on methods
  --> src/mdtest_snippet.py:11:5
   |
11 |     @singledispatch  # [singledispatch-method]
   |     ^^^^^^^^^^^^^^^
help: Replace with `@singledispatchmethod`
   |
10 |     # snapshot: singledispatch-method
   -     @singledispatch  # [singledispatch-method]
11 +     @singledispatchmethod  # [singledispatch-method]
12 |     @classmethod
   |
note: This is an unsafe fix and may change runtime behavior
```

The same unsafe replacement is offered for an instance method.

```py
    # snapshot: singledispatch-method
    @singledispatch  # [singledispatch-method]
    def move(self, position):
        pass

```

```snapshot
error[PLE1519]: `@singledispatch` decorator should not be used on methods
  --> src/mdtest_snippet.py:17:5
   |
17 |     @singledispatch  # [singledispatch-method]
   |     ^^^^^^^^^^^^^^^
help: Replace with `@singledispatchmethod`
   |
16 |     # snapshot: singledispatch-method
   -     @singledispatch  # [singledispatch-method]
17 +     @singledispatchmethod  # [singledispatch-method]
18 |     def move(self, position):
   |
note: This is an unsafe fix and may change runtime behavior
```

A method already using `@singledispatchmethod` is accepted.

```py
    @singledispatchmethod
    def place(self, position):
        pass

```

A static method using `@singledispatch` is also reported.

```py
    # snapshot: singledispatch-method
    @singledispatch  # [singledispatch-method]
    @staticmethod
    def do(position):
        pass

```

```snapshot
error[PLE1519]: `@singledispatch` decorator should not be used on methods
  --> src/mdtest_snippet.py:26:5
   |
26 |     @singledispatch  # [singledispatch-method]
   |     ^^^^^^^^^^^^^^^
help: Replace with `@singledispatchmethod`
   |
25 |     # snapshot: singledispatch-method
   -     @singledispatch  # [singledispatch-method]
26 +     @singledispatchmethod  # [singledispatch-method]
27 |     @staticmethod
   |
note: This is an unsafe fix and may change runtime behavior
```

These `.register` method decorators are not reported by Ruff.

```py
    @convert_position.register
    @classmethod
    def _(cls, position: str) -> tuple:
        position_a, position_b = position.split(",")
        return (int(position_a), int(position_b))

    @convert_position.register
    @classmethod
    def _(cls, position: tuple) -> str:
        return f"{position[0]},{position[1]}"

```

<!-- fmt:on -->
