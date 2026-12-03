# `private-type-parameter` (`UP049`)

```toml
target-version = "py315"
lint.select = ["UP049"]
```

## Private names in signatures and uses

<!-- fmt:off -->

PEP 695 type parameters are local to their class or function. Ruff safely removes a leading
underscore and renames matching references.

```py
# snapshot: private-type-parameter
class Generic[_T]:
    buf: list[_T]

    def append(self, t: _T):
        self.buf.append(t)

```

```snapshot
error[UP049]: Generic class uses private type parameters
 --> src/mdtest_snippet.py:2:15
  |
2 | class Generic[_T]:
  |               ^^
help: Rename type parameter to remove leading underscores
  |
1 | # snapshot: private-type-parameter
  - class Generic[_T]:
  -     buf: list[_T]
2 + class Generic[T]:
3 +     buf: list[T]
4 |
  -     def append(self, t: _T):
5 +     def append(self, t: T):
6 |         self.buf.append(t)
  |
```

The same rename applies to a generic function’s argument, result, and body.

```py

# snapshot: private-type-parameter
def second[_T](var: tuple[_T]) -> _T:
    y: _T = var[1]
    return y

```

```snapshot
error[UP049]: Generic function uses private type parameters
  --> src/mdtest_snippet.py:10:12
   |
10 | def second[_T](var: tuple[_T]) -> _T:
   |            ^^
help: Rename type parameter to remove leading underscores
   |
9  | # snapshot: private-type-parameter
   - def second[_T](var: tuple[_T]) -> _T:
   -     y: _T = var[1]
10 + def second[T](var: tuple[T]) -> T:
11 +     y: T = var[1]
12 |     return y
   |
```

Each parameter is diagnosed separately, and comments beside the parameters remain in place.

```py

def many_generics[
    # snapshot: private-type-parameter
    _T,  # first generic
    # snapshot: private-type-parameter
    _U,  # second generic
](args):
    return args
```

```snapshot
error[UP049]: Generic function uses private type parameters
  --> src/mdtest_snippet.py:17:5
   |
17 |     _T,  # first generic
   |     ^^
help: Rename type parameter to remove leading underscores
   |
16 |     # snapshot: private-type-parameter
   -     _T,  # first generic
17 +     T,  # first generic
18 |     # snapshot: private-type-parameter
   |


error[UP049]: Generic function uses private type parameters
  --> src/mdtest_snippet.py:19:5
   |
19 |     _U,  # second generic
   |     ^^
help: Rename type parameter to remove leading underscores
   |
18 |     # snapshot: private-type-parameter
   -     _U,  # second generic
19 +     U,  # second generic
20 | ](args):
   |
```

Quoted type references are renamed, but the literal string inside `Literal` is preserved.

```py


from typing import Literal, cast


# snapshot: private-type-parameter
def f[_T](v):
    cast("_T", v)
    cast("Literal['_T']")
    cast("list[_T]", v)

```

```snapshot
error[UP049]: Generic function uses private type parameters
  --> src/mdtest_snippet.py:28:7
   |
28 | def f[_T](v):
   |       ^^
help: Rename type parameter to remove leading underscores
   |
27 | # snapshot: private-type-parameter
   - def f[_T](v):
   -     cast("_T", v)
28 + def f[T](v):
29 +     cast("T", v)
30 |     cast("Literal['_T']")
   -     cast("list[_T]", v)
31 +     cast("list[T]", v)
   |
```

<!-- fmt:on -->

## Bounds, defaults, variadics, and conflicts

<!-- fmt:off -->

Bounds and constraints remain unchanged while the private parameter and its uses are renamed.

```py
# snapshot: private-type-parameter
class Foo[_T: str]:
    var: _T

```

```snapshot
error[UP049]: Generic class uses private type parameters
 --> src/mdtest_snippet.py:2:11
  |
2 | class Foo[_T: str]:
  |           ^^
help: Rename type parameter to remove leading underscores
  |
1 | # snapshot: private-type-parameter
  - class Foo[_T: str]:
  -     var: _T
2 + class Foo[T: str]:
3 +     var: T
4 |
  |
```

```py

# snapshot: private-type-parameter
class Foo[_T: (str, bytes)]:
    var: _T

```

```snapshot
error[UP049]: Generic class uses private type parameters
 --> src/mdtest_snippet.py:7:11
  |
7 | class Foo[_T: (str, bytes)]:
  |           ^^
help: Rename type parameter to remove leading underscores
  |
6 | # snapshot: private-type-parameter
  - class Foo[_T: (str, bytes)]:
  -     var: _T
7 + class Foo[T: (str, bytes)]:
8 +     var: T
9 |
  |
```

A default type is preserved as well.

```py

# snapshot: private-type-parameter
class Foo[_T = int]:
    var: _T

```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:12:11
   |
12 | class Foo[_T = int]:
   |           ^^
help: Rename type parameter to remove leading underscores
   |
11 | # snapshot: private-type-parameter
   - class Foo[_T = int]:
   -     var: _T
12 + class Foo[T = int]:
13 +     var: T
14 |
   |
```

Variadic tuple parameters retain their `*` marker.

```py

# snapshot: private-type-parameter
class Foo[*_Ts]:
    var: tuple[*_Ts]

```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:17:12
   |
17 | class Foo[*_Ts]:
   |            ^^^
help: Rename type parameter to remove leading underscores
   |
16 | # snapshot: private-type-parameter
   - class Foo[*_Ts]:
   -     var: tuple[*_Ts]
17 + class Foo[*Ts]:
18 +     var: tuple[*Ts]
19 |
   |
```

A `ParamSpec` retains its `**` marker.

```py

# snapshot: private-type-parameter
class C[**_P]:
    var: _P


```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:22:11
   |
22 | class C[**_P]:
   |           ^^
help: Rename type parameter to remove leading underscores
   |
21 | # snapshot: private-type-parameter
   - class C[**_P]:
   -     var: _P
22 + class C[**P]:
23 +     var: P
24 |
   |
```

Each distinct parameter in a combined declaration has its own rename and reference edits.

```py
from typing import Callable


# snapshot: private-type-parameter
# snapshot: private-type-parameter
# snapshot: private-type-parameter
# snapshot: private-type-parameter
# snapshot: private-type-parameter
class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
    @staticmethod
    def transform(t: _T, u: _U, v: _V) -> tuple[*_W] | Callable[_X, _T] | None:
        return None
```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:34:18
   |
34 | class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
   |                  ^^
help: Rename type parameter to remove leading underscores
   |
33 | # snapshot: private-type-parameter
   - class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
34 + class Everything[T, _U: str, _V: (int, float), *_W, **_X]:
35 |     @staticmethod
   -     def transform(t: _T, u: _U, v: _V) -> tuple[*_W] | Callable[_X, _T] | None:
36 +     def transform(t: T, u: _U, v: _V) -> tuple[*_W] | Callable[_X, T] | None:
37 |         return None
   |


error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:34:22
   |
34 | class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
   |                      ^^
help: Rename type parameter to remove leading underscores
   |
33 | # snapshot: private-type-parameter
   - class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
34 + class Everything[_T, U: str, _V: (int, float), *_W, **_X]:
35 |     @staticmethod
   -     def transform(t: _T, u: _U, v: _V) -> tuple[*_W] | Callable[_X, _T] | None:
36 +     def transform(t: _T, u: U, v: _V) -> tuple[*_W] | Callable[_X, _T] | None:
37 |         return None
   |


error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:34:31
   |
34 | class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
   |                               ^^
help: Rename type parameter to remove leading underscores
   |
33 | # snapshot: private-type-parameter
   - class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
34 + class Everything[_T, _U: str, V: (int, float), *_W, **_X]:
35 |     @staticmethod
   -     def transform(t: _T, u: _U, v: _V) -> tuple[*_W] | Callable[_X, _T] | None:
36 +     def transform(t: _T, u: _U, v: V) -> tuple[*_W] | Callable[_X, _T] | None:
37 |         return None
   |


error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:34:50
   |
34 | class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
   |                                                  ^^
help: Rename type parameter to remove leading underscores
   |
33 | # snapshot: private-type-parameter
   - class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
34 + class Everything[_T, _U: str, _V: (int, float), *W, **_X]:
35 |     @staticmethod
   -     def transform(t: _T, u: _U, v: _V) -> tuple[*_W] | Callable[_X, _T] | None:
36 +     def transform(t: _T, u: _U, v: _V) -> tuple[*W] | Callable[_X, _T] | None:
37 |         return None
   |


error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:34:56
   |
34 | class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
   |                                                        ^^
help: Rename type parameter to remove leading underscores
   |
33 | # snapshot: private-type-parameter
   - class Everything[_T, _U: str, _V: (int, float), *_W, **_X]:
34 + class Everything[_T, _U: str, _V: (int, float), *_W, **X]:
35 |     @staticmethod
   -     def transform(t: _T, u: _U, v: _V) -> tuple[*_W] | Callable[_X, _T] | None:
36 +     def transform(t: _T, u: _U, v: _V) -> tuple[*_W] | Callable[X, _T] | None:
37 |         return None
   |
```

A name that would become a keyword is reported without a fix.

```py


# snapshot: private-type-parameter
class F[_async]: ...

```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:41:9
   |
41 | class F[_async]: ...
   |         ^^^^^^
help: Rename type parameter to remove leading underscores
```

A conflicting name visible from the enclosing scope also prevents the fix.

```py

def f():
    type X = int

    # snapshot: private-type-parameter
    class ScopeConflict[_X]:
        var: _X
        x: X

```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:48:25
   |
48 |     class ScopeConflict[_X]:
   |                         ^^
help: Rename type parameter to remove leading underscores
```

Names made entirely of underscores, or ending in an underscore, are not reported.

```py

def f[_](x: _) -> _: ...
def g[__](x: __) -> __: ...
def h[_T_](x: _T_) -> _T_: ...
def i[__T__](x: __T__) -> __T__: ...



```

<!-- fmt:on -->

## Invalid private names and name collisions

Ruff reports a private name that cannot become a valid type parameter, or that would collide
with an existing parameter, without a fix.

<!-- fmt:off -->

```py
from typing import cast, Literal


# snapshot: private-type-parameter
class C[_0]: ...


```

```snapshot
error[UP049]: Generic class uses private type parameters
 --> src/mdtest_snippet.py:5:9
  |
5 | class C[_0]: ...
  |         ^^
help: Rename type parameter to remove leading underscores
```

Both parameter orders are checked for collisions.

```py
# snapshot: private-type-parameter
class C[T, _T]: ...
# snapshot: private-type-parameter
class C[_T, T]: ...


```

```snapshot
error[UP049]: Generic class uses private type parameters
 --> src/mdtest_snippet.py:9:12
  |
9 | class C[T, _T]: ...
  |            ^^
help: Rename type parameter to remove leading underscores


error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:11:9
   |
11 | class C[_T, T]: ...
   |         ^^
help: Rename type parameter to remove leading underscores
```

A quoted annotation inside `cast` may contain escaped single quotes.

```py
# snapshot: private-type-parameter
class C[_T]:
    v = cast('Literal[\'foo\'] | _T', ...)


```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:15:9
   |
15 | class C[_T]:
   |         ^^
help: Rename type parameter to remove leading underscores
   |
14 | # snapshot: private-type-parameter
   - class C[_T]:
   -     v = cast('Literal[\'foo\'] | _T', ...)
15 + class C[T]:
16 +     v = cast(T, ...)
17 |
   |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

A method type parameter cannot be renamed to a name visible in the enclosing class.

```py
class C[T]:
    # snapshot: private-type-parameter
    def f[_T](self):  # No fix, collides with `T` from outer scope
        v1 = cast(_T, ...)
        v2 = cast('_T', ...)


```

```snapshot
error[UP049]: Generic function uses private type parameters
  --> src/mdtest_snippet.py:21:11
   |
21 |     def f[_T](self):  # No fix, collides with `T` from outer scope
   |           ^^
help: Rename type parameter to remove leading underscores
```

Class variables and nested type parameters also prevent a conflicting rename.

```py
# snapshot: private-type-parameter
class C[_T]:
    T = 42

    v1 = cast(_T, ...)
    v2 = cast('_T', ...)


# snapshot: private-type-parameter
class C[_T]:
    def f[T](self):
        v1 = cast(_T, ...)
        v2 = cast('_T', ...)
```

```snapshot
error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:27:9
   |
27 | class C[_T]:
   |         ^^
help: Rename type parameter to remove leading underscores


error[UP049]: Generic class uses private type parameters
  --> src/mdtest_snippet.py:35:9
   |
35 | class C[_T]:
   |         ^^
help: Rename type parameter to remove leading underscores
```

<!-- fmt:on -->
