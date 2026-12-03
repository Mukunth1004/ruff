# `useless-object-inheritance` (`UP004`)

```toml
target-version = "py315"
lint.select = ["UP004"]
```

## An explicit object base

A class implicitly inherits from `object`; removing the explicit base is safe when the fix does
not remove a comment.

<!-- fmt:off -->

```py
class A:
    ...


# snapshot: useless-object-inheritance
class A(object):
    ...



```

```snapshot
error[UP004]: Class `A` inherits from `object`
 --> src/mdtest_snippet.py:6:9
  |
6 | class A(object):
  |         ^^^^^^
help: Remove `object` inheritance
  |
5 | # snapshot: useless-object-inheritance
  - class A(object):
6 + class A:
7 |     ...
  |
```

An explicit builtin `object` base is also redundant alongside another base, in either order.

```py
# snapshot: useless-object-inheritance
class B(A, object):
    ...
```

```snapshot
error[UP004]: Class `B` inherits from `object`
  --> src/mdtest_snippet.py:12:12
   |
12 | class B(A, object):
   |            ^^^^^^
help: Remove `object` inheritance
   |
11 | # snapshot: useless-object-inheritance
   - class B(A, object):
12 + class B(A):
13 |     ...
   |
```

```py
# snapshot: useless-object-inheritance
class B(object, A):
    ...
```

```snapshot
error[UP004]: Class `B` inherits from `object`
  --> src/mdtest_snippet.py:15:9
   |
15 | class B(object, A):
   |         ^^^^^^
help: Remove `object` inheritance
   |
14 | # snapshot: useless-object-inheritance
   - class B(object, A):
15 + class B(A):
16 |     ...
   |
```

A multiline first base is removed without changing the other base.

```py
class B(
    # snapshot: useless-object-inheritance
    object,
    A,
):
    ...
```

```snapshot
error[UP004]: Class `B` inherits from `object`
  --> src/mdtest_snippet.py:19:5
   |
19 |     object,
   |     ^^^^^^
help: Remove `object` inheritance
   |
18 |     # snapshot: useless-object-inheritance
   -     object,
19 |     A,
   |
```

A nearby comment makes the fix unsafe, although the comment itself remains in place.

```py
class B(
    # snapshot: useless-object-inheritance
    object,
    # Comment on A.
    A,
):
    ...
```

```snapshot
error[UP004]: Class `B` inherits from `object`
  --> src/mdtest_snippet.py:25:5
   |
25 |     object,
   |     ^^^^^^
help: Remove `object` inheritance
   |
24 |     # snapshot: useless-object-inheritance
   -     object,
25 |     # Comment on A.
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Repeated bases, decorators, and shadowing

The function uses the later module-level `object` binding and is not reported. Repeated builtin
`object` bases are diagnosed separately.

<!-- fmt:off -->

Repeated builtin bases can each be safely removed.

```py
def f():
    class A(object):
        ...


# snapshot: useless-object-inheritance
# snapshot: useless-object-inheritance
class A(object, object):
    ...


```

```snapshot
error[UP004]: Class `A` inherits from `object`
 --> src/mdtest_snippet.py:8:9
  |
8 | class A(object, object):
  |         ^^^^^^
help: Remove `object` inheritance
  |
7 | # snapshot: useless-object-inheritance
  - class A(object, object):
8 + class A(object):
9 |     ...
  |


error[UP004]: Class `A` inherits from `object`
 --> src/mdtest_snippet.py:8:17
  |
8 | class A(object, object):
  |                 ^^^^^^
help: Remove `object` inheritance
  |
7 | # snapshot: useless-object-inheritance
  - class A(object, object):
8 + class A(object):
9 |     ...
  |
```

A decorator does not change the safe removal.

```py
@decorator()
# snapshot: useless-object-inheritance
class A(object):
    ...

```

```snapshot
error[UP004]: Class `A` inherits from `object`
  --> src/mdtest_snippet.py:14:9
   |
14 | class A(object):
   |         ^^^^^^
help: Remove `object` inheritance
   |
13 | # snapshot: useless-object-inheritance
   - class A(object):
14 + class A:
15 |     ...
   |
```

Text resembling a class header inside a decorator comment is preserved.

```py
@decorator()  # class A(object):
# snapshot: useless-object-inheritance
class A(object):
    ...


```

```snapshot
error[UP004]: Class `A` inherits from `object`
  --> src/mdtest_snippet.py:19:9
   |
19 | class A(object):
   |         ^^^^^^
help: Remove `object` inheritance
   |
18 | # snapshot: useless-object-inheritance
   - class A(object):
19 + class A:
20 |     ...
   |
```

After assigning a class to `object`, that name no longer denotes the builtin.

```py
object = A


class B(object):
    ...


```

The qualified `builtins.object` base remains recognizable despite the shadowed name.

```py
import builtins

# snapshot: useless-object-inheritance
class Unusual(builtins.object):
    ...

```

```snapshot
error[UP004]: Class `Unusual` inherits from `object`
  --> src/mdtest_snippet.py:33:15
   |
33 | class Unusual(builtins.object):
   |               ^^^^^^^^^^^^^^^
help: Remove `object` inheritance
   |
32 | # snapshot: useless-object-inheritance
   - class Unusual(builtins.object):
33 + class Unusual:
34 |     ...
   |
```

<!-- fmt:on -->
