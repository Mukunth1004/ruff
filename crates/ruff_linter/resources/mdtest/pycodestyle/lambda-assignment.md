# `lambda-assignment` (`E731`)

```toml
target-version = "py315"
lint.select = ["E731"]
```

<!-- fmt:off -->

## Lambda assignments in functions

Assigning a lambda directly to a name is reported. The unsafe fix rewrites the assignment as a
function definition, which changes the callable’s observable name.

```py
def scope():
    # snapshot: lambda-assignment
    f = lambda x: 2 * x

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:3:5
  |
3 |     f = lambda x: 2 * x
  |     ^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
  |
2 |     # snapshot: lambda-assignment
  -     f = lambda x: 2 * x
3 +     def f(x):
4 +         return 2 * x
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Nested assignments retain their indentation and parameters.

```py
def scope():
    while False:
        # snapshot: lambda-assignment
        this = lambda y, z: 2 * x

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:8:9
  |
8 |         this = lambda y, z: 2 * x
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `this` as a `def`
   |
7  |         # snapshot: lambda-assignment
   -         this = lambda y, z: 2 * x
8  +         def this(y, z):
9  +             return 2 * x
10 |
   |
note: This is an unsafe fix and may change runtime behavior
```

`yield` and `yield from` expressions in the lambda body remain parenthesized in the generated return.

```py
def scope():
    # snapshot: lambda-assignment
    f = lambda: (yield 1)

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:12:5
   |
12 |     f = lambda: (yield 1)
   |     ^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
11 |     # snapshot: lambda-assignment
   -     f = lambda: (yield 1)
12 +     def f():
13 +         return (yield 1)
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
def scope():
    # snapshot: lambda-assignment
    f = lambda: (yield from g())

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:16:5
   |
16 |     f = lambda: (yield from g())
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
15 |     # snapshot: lambda-assignment
   -     f = lambda: (yield from g())
16 +     def f():
17 +         return (yield from g())
   |
note: This is an unsafe fix and may change runtime behavior
```

## Other uses of lambdas

Attribute and subscript assignment, passing a lambda to a call, assigning it to several targets, and
a standalone lambda expression are not reported.

```py
def scope():
    # OK
    f = object()
    f.method = lambda: "Method"


def scope():
    # OK
    f = {}
    f["a"] = lambda x: x**2


def scope():
    # OK
    f = []
    f.append(lambda x: x**2)


def scope():
    # OK
    f = g = lambda x: x**2


def scope():
    # OK
    lambda: "no-op"

```

## Class attributes and annotated fields

An unannotated class attribute is reported. An annotated class field can intentionally use a lambda
as a default value and is accepted, including a dataclass field.

```py
class Scope:
    # snapshot: lambda-assignment
    f = lambda x: 2 * x

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:3:5
  |
3 |     f = lambda x: 2 * x
  |     ^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
  |
2 |     # snapshot: lambda-assignment
  -     f = lambda x: 2 * x
3 +     def f(x):
4 +         return 2 * x
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
class Scope:
    from typing import Callable

    # OK
    f: Callable[[int], int] = lambda x: 2 * x

```

```py
from dataclasses import dataclass
from typing import Callable

@dataclass
class FilterDataclass:
    # OK
    filter: Callable[[str], bool] = lambda _: True

```

## Previously annotated local variables

When a local variable already has an annotation, rewriting its later assignment as a function may
break type checking. Ruff shows the suggested rewrite for manual review instead of offering an
automatically applicable fix.

```py
def scope():
    from typing import Callable

    x: Callable[[int], int]
    if True:
        # snapshot: lambda-assignment
        x = lambda: 1
    else:
        # error: 9 [lambda-assignment] "Do not assign a `lambda` expression, use a `def`"
        x = lambda: 2
    return x

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:7:9
  |
7 |         x = lambda: 1
  |         ^^^^^^^^^^^^^
help: Rewrite `x` as a `def`
  |
6 |         # snapshot: lambda-assignment
  -         x = lambda: 1
7 +         def x():
8 +             return 1
9 |     else:
  |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

## Callable annotations

The fix carries compatible `Callable` parameter and return annotations into the generated function.
A `ParamSpec` cannot be used as the parameter annotation list of the generated function.

```py
def scope():

    from typing import Callable, ParamSpec

    # ParamSpec cannot be used in this context, so do not preserve the annotation.
    P = ParamSpec("P")
    # snapshot: lambda-assignment
    f: Callable[P, int] = lambda *args: len(args)

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:8:5
  |
8 |     f: Callable[P, int] = lambda *args: len(args)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
7  |     # snapshot: lambda-assignment
   -     f: Callable[P, int] = lambda *args: len(args)
8  +     def f(*args) -> int:
9  +         return len(args)
10 |
   |
note: This is an unsafe fix and may change runtime behavior
```

An empty argument list and an ellipsis preserve the return annotation without annotating
parameters.

```py
def scope():

    from typing import Callable

    # snapshot: lambda-assignment
    f: Callable[[], None] = lambda: None

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:15:5
   |
15 |     f: Callable[[], None] = lambda: None
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
14 |     # snapshot: lambda-assignment
   -     f: Callable[[], None] = lambda: None
15 +     def f() -> None:
16 +         return None
17 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
def scope():

    from typing import Callable

    # snapshot: lambda-assignment
    f: Callable[..., None] = lambda a, b: None

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:22:5
   |
22 |     f: Callable[..., None] = lambda a, b: None
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
21 |     # snapshot: lambda-assignment
   -     f: Callable[..., None] = lambda a, b: None
22 +     def f(a, b) -> None:
23 +         return None
24 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Concrete argument types are copied to the corresponding parameters.

```py
def scope():

    from typing import Callable

    # snapshot: lambda-assignment
    f: Callable[[int], int] = lambda x: 2 * x

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:29:5
   |
29 |     f: Callable[[int], int] = lambda x: 2 * x
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
28 |     # snapshot: lambda-assignment
   -     f: Callable[[int], int] = lambda x: 2 * x
29 +     def f(x: int) -> int:
30 +         return 2 * x
31 |
   |
note: This is an unsafe fix and may change runtime behavior
```

`collections.abc.Callable` is recognized as well, including tuple returns and positional-only
parameters.

```py
def scope():

    from collections.abc import Callable

    # snapshot: lambda-assignment
    f: Callable[[str, int], str] = lambda a, b: a * b

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:36:5
   |
36 |     f: Callable[[str, int], str] = lambda a, b: a * b
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
35 |     # snapshot: lambda-assignment
   -     f: Callable[[str, int], str] = lambda a, b: a * b
36 +     def f(a: str, b: int) -> str:
37 +         return a * b
38 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
def scope():

    from collections.abc import Callable

    # snapshot: lambda-assignment
    f: Callable[[str, int], tuple[str, int]] = lambda a, b: (a, b)

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:43:5
   |
43 |     f: Callable[[str, int], tuple[str, int]] = lambda a, b: (a, b)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
42 |     # snapshot: lambda-assignment
   -     f: Callable[[str, int], tuple[str, int]] = lambda a, b: (a, b)
43 +     def f(a: str, b: int) -> tuple[str, int]:
44 +         return (a, b)
45 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
def scope():

    from collections.abc import Callable

    # snapshot: lambda-assignment
    f: Callable[[str, int, list[str]], list[str]] = lambda a, b, /, c: [*c, a * b]

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:50:5
   |
50 |     f: Callable[[str, int, list[str]], list[str]] = lambda a, b, /, c: [*c, a * b]
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f` as a `def`
   |
49 |     # snapshot: lambda-assignment
   -     f: Callable[[str, int, list[str]], list[str]] = lambda a, b, /, c: [*c, a * b]
50 +     def f(a: str, b: int, /, c: list[str]) -> list[str]:
51 +         return [*c, a * b]
52 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The same return annotation is preserved for both a `ParamSpec` and an ellipsis
([#20097](https://github.com/astral-sh/ruff/issues/20097)).

```py
def scope():
    from collections.abc import Callable
    from typing import ParamSpec

    P = ParamSpec("P")
    # snapshot: lambda-assignment
    f1: Callable[P, str] = lambda x: str(x)
    # snapshot: lambda-assignment
    f2: Callable[..., str] = lambda x: str(x)

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:58:5
   |
58 |     f1: Callable[P, str] = lambda x: str(x)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f1` as a `def`
   |
57 |     # snapshot: lambda-assignment
   -     f1: Callable[P, str] = lambda x: str(x)
58 +     def f1(x) -> str:
59 +         return str(x)
60 |     # snapshot: lambda-assignment
   |
note: This is an unsafe fix and may change runtime behavior


error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:60:5
   |
60 |     f2: Callable[..., str] = lambda x: str(x)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `f2` as a `def`
   |
59 |     # snapshot: lambda-assignment
   -     f2: Callable[..., str] = lambda x: str(x)
60 +     def f2(x) -> str:
61 +         return str(x)
   |
note: This is an unsafe fix and may change runtime behavior
```

## Parenthesized class attributes

Parentheses around a class attribute’s lambda are reflected in the generated return expression,
including when the body contains arithmetic.

```py
class TemperatureScales(Enum):
    # snapshot: lambda-assignment
    CELSIUS = (lambda deg_c: deg_c)
    # snapshot: lambda-assignment
    FAHRENHEIT = (lambda deg_c: deg_c * 9 / 5 + 32)

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:3:5
  |
3 |     CELSIUS = (lambda deg_c: deg_c)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `CELSIUS` as a `def`
  |
2 |     # snapshot: lambda-assignment
  -     CELSIUS = (lambda deg_c: deg_c)
3 +     def CELSIUS(deg_c):
4 +         return (deg_c)
5 |     # snapshot: lambda-assignment
  |
note: This is an unsafe fix and may change runtime behavior


error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:5:5
  |
5 |     FAHRENHEIT = (lambda deg_c: deg_c * 9 / 5 + 32)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `FAHRENHEIT` as a `def`
  |
4 |     # snapshot: lambda-assignment
  -     FAHRENHEIT = (lambda deg_c: deg_c * 9 / 5 + 32)
5 +     def FAHRENHEIT(deg_c):
6 +         return (deg_c * 9 / 5 + 32)
  |
note: This is an unsafe fix and may change runtime behavior
```

## Multiline and formatted lambda bodies

The fix preserves a tuple containing an assignment expression
([#7141](https://github.com/astral-sh/ruff/issues/7141)).

```py
def scope():

    # snapshot: lambda-assignment
    f = lambda: (
        i := 1,
    )

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
 --> src/mdtest_snippet.py:4:5
  |
4 | /     f = lambda: (
5 | |         i := 1,
6 | |     )
  | |_____^
help: Rewrite `f` as a `def`
  |
3 |     # snapshot: lambda-assignment
  -     f = lambda: (
  -         i := 1,
  -     )
4 +     def f():
5 +         return (
6 +             i := 1,
7 +         )
8 |
  |
note: This is an unsafe fix and may change runtime behavior
```

A multiline string retains its original indentation
([#7720](https://github.com/astral-sh/ruff/issues/7720)), and numeric separator spelling is retained
([#10277](https://github.com/astral-sh/ruff/issues/10277)).

```py
# snapshot: lambda-assignment
x = lambda: """
        a
    b
"""

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:9:1
   |
 9 | / x = lambda: """
10 | |         a
11 | |     b
12 | | """
   | |___^
help: Rewrite `x` as a `def`
   |
8  | # snapshot: lambda-assignment
   - x = lambda: """
9  + def x():
10 +     return """
11 |         a
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: lambda-assignment
at_least_one_million = lambda _: _ >= 1_000_000

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:15:1
   |
15 | at_least_one_million = lambda _: _ >= 1_000_000
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite `at_least_one_million` as a `def`
   |
14 | # snapshot: lambda-assignment
   - at_least_one_million = lambda _: _ >= 1_000_000
15 + def at_least_one_million(_):
16 +     return _ >= 1_000_000
17 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Comments inside parentheses remain in the generated return expression, including when that
expression is an assignment expression.

```py
# snapshot: lambda-assignment
x = lambda: (
    # comment
    5 + 10
)

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:18:1
   |
18 | / x = lambda: (
19 | |     # comment
20 | |     5 + 10
21 | | )
   | |_^
help: Rewrite `x` as a `def`
   |
17 | # snapshot: lambda-assignment
   - x = lambda: (
18 + def x():
19 +     return (
20 |     # comment
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: lambda-assignment
x = lambda: (
    # comment
    y := 10
)

```

```snapshot
error[E731]: Do not assign a `lambda` expression, use a `def`
  --> src/mdtest_snippet.py:24:1
   |
24 | / x = lambda: (
25 | |     # comment
26 | |     y := 10
27 | | )
   | |_^
help: Rewrite `x` as a `def`
   |
23 | # snapshot: lambda-assignment
   - x = lambda: (
24 + def x():
25 +     return (
26 |     # comment
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
