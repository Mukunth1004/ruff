# `mutable-parameter-default` (`B006`)

```toml
lint.select = ["B006", "B008"]
```

## `collections`

Mutable types from `collections` should trigger `mutable-parameter-default` (`B006`) instead of `function-call-in-parameter-default` (`B008`).

```py
import collections

def f(
    a=collections.ChainMap(),  # error: [mutable-parameter-default]
    b=collections.UserDict(),  # error: [mutable-parameter-default]
    c=collections.UserList(),  # error: [mutable-parameter-default]
    d=collections.UserString(""),  # error: [mutable-parameter-default]
):
    pass
```

## `weakref`

Weak reference container types from `weakref` should trigger `mutable-parameter-default` (`B006`) instead of `function-call-in-parameter-default` (`B008`).

```py
import weakref

def f(
    a=weakref.WeakKeyDictionary(),  # error: [mutable-parameter-default]
    b=weakref.WeakValueDictionary(),  # error: [mutable-parameter-default]
    c=weakref.WeakSet(),  # error: [mutable-parameter-default]
):
    pass
```

## Additional immutable calls

An annotation for a configured immutable type suppresses the mutable-default warning. A name that
was not imported does not resolve to the configured type and still receives the unsafe `None` fix.

```toml
target-version = "py315"
lint.select = ["B006"]
lint.flake8-bugbear.extend-immutable-calls = ["custom.ImmutableTypeA", "custom.ImmutableTypeB"]
```

<!-- fmt:off -->

```py
import custom
from custom import ImmutableTypeB


def okay(foo: ImmutableTypeB = []):
    ...


def okay(foo: custom.ImmutableTypeA = []):
    ...


def okay(foo: custom.ImmutableTypeB = []):
    ...


# snapshot: mutable-parameter-default
def error_due_to_missing_import(foo: ImmutableTypeA = []):
    ...

```

```snapshot
error[B006]: Do not use mutable data structures for parameter defaults
  --> src/mdtest_snippet.py:18:55
   |
18 | def error_due_to_missing_import(foo: ImmutableTypeA = []):
   |                                                       ^^
help: Replace with `None`; initialize within function
   |
17 | # snapshot: mutable-parameter-default
   - def error_due_to_missing_import(foo: ImmutableTypeA = []):
18 + def error_due_to_missing_import(foo: ImmutableTypeA = None):
19 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
