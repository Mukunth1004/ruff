# `load-before-global-declaration` (`PLE0118`)

```toml
target-version = "py315"
lint.select = ["PLE0118"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Uses before a global declaration

<!-- fmt:off -->

Ruff reports a name used before a `global` declaration in the same scope. The message identifies the
physical line of that declaration.

```py
def f():
    print(x)  # snapshot: load-before-global-declaration

    global x

    print(x)


```

```snapshot
error[PLE0118]: Name `x` is used prior to global declaration on line 4
 --> src/mdtest_snippet.py:2:11
  |
2 |     print(x)  # snapshot: load-before-global-declaration
  |           ^
```

A second `global` declaration is checked even after an earlier declaration of the same name.

```py
def f():
    global x

    print(x)  # error: 11 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 14"

    global x

    print(x)


```

The same check applies when a declaration names several global bindings.

```py
def f():
    print(x)  # error: 11 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 22"

    global x, y

    print(x)


def f():
    global x, y

    print(x)  # error: 11 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 32"

    global x, y

    print(x)


```

An assignment before a later declaration is reported too.

```py
def f():
    x = 1  # snapshot: load-before-global-declaration

    global x

    x = 1


def f():
    global x

    x = 1  # error: 5 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 50"

    global x

    x = 1


```

```snapshot
error[PLE0118]: Name `x` is used prior to global declaration on line 40
  --> src/mdtest_snippet.py:38:5
   |
38 |     x = 1  # snapshot: load-before-global-declaration
   |     ^
```

Deleting a binding before its declaration is another use of the name.

```py
def f():
    del x  # snapshot: load-before-global-declaration

    global x, y

    del x


def f():
    global x, y

    del x  # error: 9 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 68"

    global x, y

    del x


```

```snapshot
error[PLE0118]: Name `x` is used prior to global declaration on line 58
  --> src/mdtest_snippet.py:56:9
   |
56 |     del x  # snapshot: load-before-global-declaration
   |         ^
```

Single-name and multiple-name declarations are checked consistently even when repeated in one scope.

```py
def f():
    del x  # error: 9 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 76"

    global x

    del x


def f():
    global x

    del x  # error: 9 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 86"

    global x

    del x


def f():
    del x  # error: 9 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 94"

    global x, y

    del x


def f():
    global x, y

    del x  # error: 9 [load-before-global-declaration] "Name `x` is used prior to global declaration on line 104"

    global x, y

    del x


```

A name referenced by a debug f-string is still a use.

```py
def f():
    print(f"{x=}")  # snapshot: load-before-global-declaration
    global x


```

```snapshot
error[PLE0118]: Name `x` is used prior to global declaration on line 111
   --> src/mdtest_snippet.py:110:14
    |
110 |     print(f"{x=}")  # snapshot: load-before-global-declaration
    |              ^
```

Reading, assigning, or deleting a name only after its declaration is accepted.

```py
def f():
    global x

    print(x)


def f():
    global x, y

    print(x)


def f():
    global x

    x = 1


def f():
    global x, y

    x = 1


def f():
    global x

    del x


def f():
    global x, y

    del x


def f():
    global x
    print(f"{x=}")

```

Ruff also reports a module-level assignment before a `global` declaration.

```py

# A module-level assignment before global is also reported.
x = None  # snapshot: load-before-global-declaration
global x

```

```snapshot
error[PLE0118]: Name `x` is used prior to global declaration on line 157
   --> src/mdtest_snippet.py:156:1
    |
156 | x = None  # snapshot: load-before-global-declaration
    | ^
```

<!-- fmt:on -->
