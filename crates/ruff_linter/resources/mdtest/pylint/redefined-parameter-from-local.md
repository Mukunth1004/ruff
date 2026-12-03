# `redefined-parameter-from-local` (`PLR1704`)

```toml
target-version = "py315"
lint.select = ["PLR1704"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Reusing parameter names

<!-- fmt:off -->

A loop or exception handler using a name other than the function parameter is accepted.

```py
def func(a):
    for b in range(1):
        ...


def func(a):
    try:
        ...
    except ValueError:
        ...
    except KeyError:
        ...

```

A variable outside the function scope does not redefine its parameter, and the dummy name `_` is
exempt.

```py

if True:
    def func(a):
        ...
else:
    for a in range(1):
        print(a)


def func(_):
    for _ in range(1):
        ...


```

Comprehension targets have their own scope and do not redefine the enclosing function parameter.

```py
def func(foo):
    for _ in bar(foo for foo in [1]):
        pass


def func(foo):
    for _ in bar((foo := 1) for foo in [1]):
        pass


```

Ruff reports a loop target that reuses a function parameter name.

```py
def func(a):
    # snapshot: redefined-parameter-from-local
    for a in range(1):
        ...


def func(i):
    # error: 9 [redefined-parameter-from-local] "Redefining parameter with the local name `i`"
    for i in range(10):
        print(i)


```

```snapshot
error[PLR1704]: Redefining parameter with the local name `a`
  --> src/mdtest_snippet.py:40:9
   |
40 |     for a in range(1):
   |         ^
```

An exception-handler target can also redefine a parameter.

```py
def func(e):
    try:
        ...
    # snapshot: redefined-parameter-from-local
    except Exception as e:
        print(e)


```

```snapshot
error[PLR1704]: Redefining parameter with the local name `e`
  --> src/mdtest_snippet.py:54:25
   |
54 |     except Exception as e:
   |                         ^
```

The target of a `with` statement is checked.

```py
def func(f):
    # snapshot: redefined-parameter-from-local
    with open('', ) as f:
        print(f)


```

```snapshot
error[PLR1704]: Redefining parameter with the local name `f`
  --> src/mdtest_snippet.py:60:24
   |
60 |     with open('', ) as f:
   |                        ^
```

Tuple and list destructuring report each target that matches a parameter.

```py
def func(a, b):
    # snapshot: redefined-parameter-from-local
    # snapshot: redefined-parameter-from-local
    with context() as (a, b, c):
        print(a, b, c)


def func(a, b):
    # snapshot: redefined-parameter-from-local
    # snapshot: redefined-parameter-from-local
    with context() as [a, b, c]:
        print(a, b, c)


```

```snapshot
error[PLR1704]: Redefining parameter with the local name `a`
  --> src/mdtest_snippet.py:67:24
   |
67 |     with context() as (a, b, c):
   |                        ^


error[PLR1704]: Redefining parameter with the local name `b`
  --> src/mdtest_snippet.py:67:27
   |
67 |     with context() as (a, b, c):
   |                           ^


error[PLR1704]: Redefining parameter with the local name `a`
  --> src/mdtest_snippet.py:74:24
   |
74 |     with context() as [a, b, c]:
   |                        ^


error[PLR1704]: Redefining parameter with the local name `b`
  --> src/mdtest_snippet.py:74:27
   |
74 |     with context() as [a, b, c]:
   |                           ^
```

The check also handles multiple context managers.

```py
def func(a):
    # snapshot: redefined-parameter-from-local
    with open('foo.py', ) as f, open('bar.py') as a:
        ...


```

```snapshot
error[PLR1704]: Redefining parameter with the local name `a`
  --> src/mdtest_snippet.py:80:51
   |
80 |     with open('foo.py', ) as f, open('bar.py') as a:
   |                                                   ^
```

Each nested function is checked against its own parameters.

```py
def func(a):
    def bar(b):
        # error: 13 [redefined-parameter-from-local] "Redefining parameter with the local name `a`"
        for a in range(1):
            print(a)


def func(a):
    def bar(b):
        # snapshot: redefined-parameter-from-local
        for b in range(1):
            print(b)


```

```snapshot
error[PLR1704]: Redefining parameter with the local name `b`
  --> src/mdtest_snippet.py:94:13
   |
94 |         for b in range(1):
   |             ^
```

Default argument values do not change which function parameter a loop target redefines.

```py
def func(a=1):
    def bar(b=2):
        # snapshot: redefined-parameter-from-local
        for a in range(1):
            print(a)
        # error: 13 [redefined-parameter-from-local] "Redefining parameter with the local name `b`"
        for b in range(1):
            print(b)

```

```snapshot
error[PLR1704]: Redefining parameter with the local name `a`
   --> src/mdtest_snippet.py:101:13
    |
101 |         for a in range(1):
    |             ^
```

<!-- fmt:on -->
