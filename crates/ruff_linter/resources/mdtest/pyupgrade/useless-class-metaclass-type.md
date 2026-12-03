# `useless-class-metaclass-type` (`UP050`)

```toml
target-version = "py315"
lint.select = ["UP050"]
```

## Default metaclass

`type` is the default metaclass. Removing the explicit keyword is safe when the fix does not
remove a comment. A class that does not specify a metaclass is not reported.

<!-- fmt:off -->

```py
class A:
    ...


# snapshot: useless-class-metaclass-type
class A(metaclass=type):
    ...



```

```snapshot
error[UP050]: Class `A` uses `metaclass=type`, which is redundant
 --> src/mdtest_snippet.py:6:9
  |
6 | class A(metaclass=type):
  |         ^^^^^^^^^^^^^^
help: Remove `metaclass=type`
  |
5 | # snapshot: useless-class-metaclass-type
  - class A(metaclass=type):
6 + class A:
7 |     ...
  |
```

The explicit default metaclass is also redundant when the class has another base.

```py
# snapshot: useless-class-metaclass-type
class B(A, metaclass=type):
    ...
```

```snapshot
error[UP050]: Class `B` uses `metaclass=type`, which is redundant
  --> src/mdtest_snippet.py:12:12
   |
12 | class B(A, metaclass=type):
   |            ^^^^^^^^^^^^^^
help: Remove `metaclass=type`
   |
11 | # snapshot: useless-class-metaclass-type
   - class B(A, metaclass=type):
12 + class B(A):
13 |     ...
   |
```

<!-- fmt:on -->

## Shadowed and qualified names

The nested class uses the later module-level `type` binding, as does `Foo`; neither refers to the
builtin metaclass.

<!-- fmt:off -->

```py
def foo():
    class A(metaclass=type):
        ...


type = str

class Foo(metaclass=type):
    ...
```

A qualified `builtins.type` still refers to the default metaclass and can be removed safely.

```py


import builtins

# snapshot: useless-class-metaclass-type
class A(metaclass=builtins.type):
    ...
```

```snapshot
error[UP050]: Class `A` uses `metaclass=type`, which is redundant
  --> src/mdtest_snippet.py:15:9
   |
15 | class A(metaclass=builtins.type):
   |         ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `metaclass=type`
   |
14 | # snapshot: useless-class-metaclass-type
   - class A(metaclass=builtins.type):
15 + class A:
16 |     ...
   |
```

<!-- fmt:on -->
