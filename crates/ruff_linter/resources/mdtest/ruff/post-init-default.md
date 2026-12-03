# `post-init-default` (`RUF033`)

```toml
target-version = "py315"
lint.select = ["RUF033"]
```

## Dataclass post-init defaults

<!-- fmt:off -->

A dataclass can accept `InitVar` values in `__post_init__` without defaults.

```py
from dataclasses import InitVar, dataclass


@dataclass
class Foo:
    bar: InitVar[int] = 0
    baz: InitVar[int] = 1

    def __post_init__(self, bar, baz) -> None: ...


```

Defaults on `__post_init__` parameters are reported. When matching fields already exist, Ruff
cannot offer a fix.

```py
@dataclass
class Foo:
    bar: InitVar[int] = 0
    baz: InitVar[int] = 1

    # snapshot: post-init-default
    # snapshot: post-init-default
    def __post_init__(self, bar = 11, baz = 11) -> None: ...

```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:19:35
   |
19 |     def __post_init__(self, bar = 11, baz = 11) -> None: ...
   |                                   ^^
help: Use `dataclasses.InitVar` instead


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:19:45
   |
19 |     def __post_init__(self, bar = 11, baz = 11) -> None: ...
   |                                             ^^
help: Use `dataclasses.InitVar` instead
```

Without conflicting fields, the unsafe fix moves each default into an `InitVar` field and removes
it from the method signature.

```py

@dataclass
class Foo:
    # snapshot: post-init-default
    # snapshot: post-init-default
    def __post_init__(self, bar = 11, baz = 11) -> None: ...


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:26:35
   |
26 |     def __post_init__(self, bar = 11, baz = 11) -> None: ...
   |                                   ^^
help: Use `dataclasses.InitVar` instead
   |
25 |     # snapshot: post-init-default
   -     def __post_init__(self, bar = 11, baz = 11) -> None: ...
26 +     bar: InitVar = 11
27 +     def __post_init__(self, bar, baz = 11) -> None: ...
28 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:26:45
   |
26 |     def __post_init__(self, bar = 11, baz = 11) -> None: ...
   |                                             ^^
help: Use `dataclasses.InitVar` instead
   |
25 |     # snapshot: post-init-default
   -     def __post_init__(self, bar = 11, baz = 11) -> None: ...
26 +     baz: InitVar = 11
27 +     def __post_init__(self, bar = 11, baz) -> None: ...
28 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Other method names, a top-level function named `__post_init__`, and a method on an ordinary class
are accepted.

```py
@dataclass
class Foo:
    def __something_else__(self, bar = 11, baz = 11) -> None: ...


def __post_init__(foo: bool = True) -> None: ...


class Foo:
    def __post_init__(self, x="hmm") -> None: ...


```

An annotated parameter becomes an `InitVar` field with the same annotation.

```py
@dataclass
class Foo:
    # snapshot: post-init-default
    # snapshot: post-init-default
    def __post_init__(self, bar: int = 11, baz: Something[Whatever | None] = 11) -> None: ...


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:45:40
   |
45 |     def __post_init__(self, bar: int = 11, baz: Something[Whatever | None] = 11) -> None: ...
   |                                        ^^
help: Use `dataclasses.InitVar` instead
   |
44 |     # snapshot: post-init-default
   -     def __post_init__(self, bar: int = 11, baz: Something[Whatever | None] = 11) -> None: ...
45 +     bar: InitVar[int] = 11
46 +     def __post_init__(self, bar: int, baz: Something[Whatever | None] = 11) -> None: ...
47 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:45:78
   |
45 |     def __post_init__(self, bar: int = 11, baz: Something[Whatever | None] = 11) -> None: ...
   |                                                                              ^^
help: Use `dataclasses.InitVar` instead
   |
44 |     # snapshot: post-init-default
   -     def __post_init__(self, bar: int = 11, baz: Something[Whatever | None] = 11) -> None: ...
45 +     baz: InitVar[Something[Whatever | None]] = 11
46 +     def __post_init__(self, bar: int = 11, baz: Something[Whatever | None]) -> None: ...
47 |
   |
note: This is an unsafe fix and may change runtime behavior
```

New fields are inserted just before the method, after an existing class docstring and other
attributes.

```py
@dataclass
class Foo:
    """A very helpful docstring.

    Docstrings are very important and totally not a waste of time.
    """

    ping = "pong"

    # snapshot: post-init-default
    # snapshot: post-init-default
    def __post_init__(self, bar: int = 11, baz: int = 12) -> None: ...


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:59:40
   |
59 |     def __post_init__(self, bar: int = 11, baz: int = 12) -> None: ...
   |                                        ^^
help: Use `dataclasses.InitVar` instead
   |
58 |     # snapshot: post-init-default
   -     def __post_init__(self, bar: int = 11, baz: int = 12) -> None: ...
59 +     bar: InitVar[int] = 11
60 +     def __post_init__(self, bar: int, baz: int = 12) -> None: ...
61 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:59:55
   |
59 |     def __post_init__(self, bar: int = 11, baz: int = 12) -> None: ...
   |                                                       ^^
help: Use `dataclasses.InitVar` instead
   |
58 |     # snapshot: post-init-default
   -     def __post_init__(self, bar: int = 11, baz: int = 12) -> None: ...
59 +     baz: InitVar[int] = 12
60 +     def __post_init__(self, bar: int = 11, baz: int) -> None: ...
61 |
   |
note: This is an unsafe fix and may change runtime behavior
```

An existing unannotated attribute blocks the first fix. Later defaults are still reported, but
Ruff stops offering fixes after that conflict.

```py
@dataclass
class Foo:
    bar = "should've used attrs"

    # snapshot: post-init-default
    # snapshot: post-init-default
    def __post_init__(self, bar: str = "ahhh", baz: str = "hmm") -> None: ...


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:68:40
   |
68 |     def __post_init__(self, bar: str = "ahhh", baz: str = "hmm") -> None: ...
   |                                        ^^^^^^
help: Use `dataclasses.InitVar` instead


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:68:59
   |
68 |     def __post_init__(self, bar: str = "ahhh", baz: str = "hmm") -> None: ...
   |                                                           ^^^^^
help: Use `dataclasses.InitVar` instead
```

A default containing an assignment expression is moved intact
([#18950](https://github.com/astral-sh/ruff/issues/18950)).

```py
@dataclass
class Foo:
    # snapshot: post-init-default
    def __post_init__(self, bar: int = (x := 1)) -> None:
        pass


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:74:41
   |
74 |     def __post_init__(self, bar: int = (x := 1)) -> None:
   |                                         ^^^^^^
help: Use `dataclasses.InitVar` instead
   |
73 |     # snapshot: post-init-default
   -     def __post_init__(self, bar: int = (x := 1)) -> None:
74 +     bar: InitVar[int] = (x := 1)
75 +     def __post_init__(self, bar: int) -> None:
76 |         pass
   |
note: This is an unsafe fix and may change runtime behavior
```

Multiline signatures preserve comments and commas around assignment-expression defaults.

```py
@dataclass
class Foo:
    def __post_init__(
        self,
        # snapshot: post-init-default
        bar: int = (x := 1)  #  comment
        ,
        # snapshot: post-init-default
        baz: int = (y := 2),  # comment
        # snapshot: post-init-default
        foo = (a := 1)  #  comment
        ,
        # snapshot: post-init-default
        faz = (b := 2),  # comment
    ) -> None:
        pass


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:83:21
   |
83 |         bar: int = (x := 1)  #  comment
   |                     ^^^^^^
help: Use `dataclasses.InitVar` instead
   |
79 | class Foo:
80 +     bar: InitVar[int] = (x := 1)
81 |     def __post_init__(
82 |         self,
83 |         # snapshot: post-init-default
   -         bar: int = (x := 1)  #  comment
84 +         bar: int  #  comment
85 |         ,
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:86:21
   |
86 |         baz: int = (y := 2),  # comment
   |                     ^^^^^^
help: Use `dataclasses.InitVar` instead
   |
79 | class Foo:
80 +     baz: InitVar[int] = (y := 2)
81 |     def __post_init__(
--------------------------------------------------------------------------------
86 |         # snapshot: post-init-default
   -         baz: int = (y := 2),  # comment
87 +         baz: int,  # comment
88 |         # snapshot: post-init-default
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:88:16
   |
88 |         foo = (a := 1)  #  comment
   |                ^^^^^^
help: Use `dataclasses.InitVar` instead
   |
79 | class Foo:
80 +     foo: InitVar = (a := 1)
81 |     def __post_init__(
--------------------------------------------------------------------------------
88 |         # snapshot: post-init-default
   -         foo = (a := 1)  #  comment
89 +         foo  #  comment
90 |         ,
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
  --> src/mdtest_snippet.py:91:16
   |
91 |         faz = (b := 2),  # comment
   |                ^^^^^^
help: Use `dataclasses.InitVar` instead
   |
79 | class Foo:
80 +     faz: InitVar = (b := 2)
81 |     def __post_init__(
--------------------------------------------------------------------------------
91 |         # snapshot: post-init-default
   -         faz = (b := 2),  # comment
92 +         faz,  # comment
93 |     ) -> None:
   |
note: This is an unsafe fix and may change runtime behavior
```

A comment after a constant default remains on the parameter.

```py
@dataclass
class Foo:
    def __post_init__(
        self,
        # snapshot: post-init-default
        bar: int = 1,  # comment
        # snapshot: post-init-default
        baz: int = 2,  # comment
    ) -> None:
        pass


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:101:20
    |
101 |         bar: int = 1,  # comment
    |                    ^
help: Use `dataclasses.InitVar` instead
    |
97  | class Foo:
98  +     bar: InitVar[int] = 1
99  |     def __post_init__(
100 |         self,
101 |         # snapshot: post-init-default
    -         bar: int = 1,  # comment
102 +         bar: int,  # comment
103 |         # snapshot: post-init-default
    |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:103:20
    |
103 |         baz: int = 2,  # comment
    |                    ^
help: Use `dataclasses.InitVar` instead
    |
97  | class Foo:
98  +     baz: InitVar[int] = 2
99  |     def __post_init__(
--------------------------------------------------------------------------------
103 |         # snapshot: post-init-default
    -         baz: int = 2,  # comment
104 +         baz: int,  # comment
105 |     ) -> None:
    |
note: This is an unsafe fix and may change runtime behavior
```

Parenthesized constants and generator expressions retain their grouping in the new field.

```py
@dataclass
class Foo:
    def __post_init__(
        self,
        # snapshot: post-init-default
        arg1: int = (1)  # comment
        ,
        # snapshot: post-init-default
        arg2: int = ((1))  # comment
        ,
        # snapshot: post-init-default
        arg2: int = (i for i in range(10))  # comment
        ,
    ) -> None:
        pass


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:113:22
    |
113 |         arg1: int = (1)  # comment
    |                      ^
help: Use `dataclasses.InitVar` instead
    |
109 | class Foo:
110 +     arg1: InitVar[int] = (1)
111 |     def __post_init__(
112 |         self,
113 |         # snapshot: post-init-default
    -         arg1: int = (1)  # comment
114 +         arg1: int  # comment
115 |         ,
    |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:116:23
    |
116 |         arg2: int = ((1))  # comment
    |                       ^
help: Use `dataclasses.InitVar` instead
    |
109 | class Foo:
110 +     arg2: InitVar[int] = ((1))
111 |     def __post_init__(
--------------------------------------------------------------------------------
116 |         # snapshot: post-init-default
    -         arg2: int = ((1))  # comment
117 +         arg2: int  # comment
118 |         ,
    |
note: This is an unsafe fix and may change runtime behavior


error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:119:21
    |
119 |         arg2: int = (i for i in range(10))  # comment
    |                     ^^^^^^^^^^^^^^^^^^^^^^
help: Use `dataclasses.InitVar` instead
    |
109 | class Foo:
110 +     arg2: InitVar[int] = (i for i in range(10))
111 |     def __post_init__(
--------------------------------------------------------------------------------
119 |         # snapshot: post-init-default
    -         arg2: int = (i for i in range(10))  # comment
120 +         arg2: int  # comment
121 |         ,
    |
note: This is an unsafe fix and may change runtime behavior
```

A `yield from` expression in a nested class is preserved when moved to the field.

```py
def fun_with_python_syntax():
    @dataclass
    class Foo:
        def __post_init__(
            self,
            # snapshot: post-init-default
            bar: (int) = (yield from range(5))  # comment
            ,
        ) -> None:
            ...

    return Foo


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:131:27
    |
131 |             bar: (int) = (yield from range(5))  # comment
    |                           ^^^^^^^^^^^^^^^^^^^
help: Use `dataclasses.InitVar` instead
    |
127 |     class Foo:
128 +         bar: InitVar[int] = (yield from range(5))
129 |         def __post_init__(
130 |             self,
131 |             # snapshot: post-init-default
    -             bar: (int) = (yield from range(5))  # comment
132 +             bar: (int)  # comment
133 |             ,
    |
note: This is an unsafe fix and may change runtime behavior
```

A multiline tuple default remains multiline.

```py
@dataclass
class C:
    # snapshot: post-init-default
    def __post_init__(self, x: tuple[int, ...] = (
        1,
        2,
    )) -> None:
        self.x = x


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:142:50
    |
142 |       def __post_init__(self, x: tuple[int, ...] = (
    |  __________________________________________________^
143 | |         1,
144 | |         2,
145 | |     )) -> None:
    | |_____^
help: Use `dataclasses.InitVar` instead
    |
141 |     # snapshot: post-init-default
    -     def __post_init__(self, x: tuple[int, ...] = (
142 +     x: InitVar[tuple[int, ...]] = (
143 |         1,
144 |         2,
    -     )) -> None:
145 +     )
146 +     def __post_init__(self, x: tuple[int, ...]) -> None:
147 |         self.x = x
    |
note: This is an unsafe fix and may change runtime behavior
```

A multiline string default remains a string literal.

```py
@dataclass
class D:
    # snapshot: post-init-default
    def __post_init__(self, x: int = """
    """) -> None:
        self.x = x


```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:152:38
    |
152 |       def __post_init__(self, x: int = """
    |  ______________________________________^
153 | |     """) -> None:
    | |_______^
help: Use `dataclasses.InitVar` instead
    |
151 |     # snapshot: post-init-default
    -     def __post_init__(self, x: int = """
    -     """) -> None:
152 +     x: InitVar[int] = """
153 +     """
154 +     def __post_init__(self, x: int) -> None:
155 |         self.x = x
    |
note: This is an unsafe fix and may change runtime behavior
```

No fix is offered when moving an annotation would put a method-scoped type variable outside its
scope ([#19628](https://github.com/astral-sh/ruff/issues/19628)).

```py
@dataclass
class E:
    # snapshot: post-init-default
    # snapshot: post-init-default
    def __post_init__[T: (str, bytes)](self, a: T | None = None, b: T | None = None) -> None:
        self.a = str(a)
        self.b = str(b)

```

```snapshot
error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:161:60
    |
161 |     def __post_init__[T: (str, bytes)](self, a: T | None = None, b: T | None = None) -> None:
    |                                                            ^^^^
help: Use `dataclasses.InitVar` instead


error[RUF033]: `__post_init__` method with argument defaults
   --> src/mdtest_snippet.py:161:80
    |
161 |     def __post_init__[T: (str, bytes)](self, a: T | None = None, b: T | None = None) -> None:
    |                                                                                ^^^^
help: Use `dataclasses.InitVar` instead
```

<!-- fmt:on -->
