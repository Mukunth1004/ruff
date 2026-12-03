# `class-method-receiver-not-named-cls` (`N804`)

```toml
target-version = "py315"
lint.select = ["N804"]
lint.pep8-naming.ignore-names = ["*allowed*", "*Allowed*", "*ALLOWED*", "BA"]
```

## Ignored-name configuration

First parameters of `__init_subclass__` and decorated class methods are renamed to `cls`. Ignoring the
method name does not suppress this receiver check.

```py
from abc import ABCMeta


class Class:
    # snapshot: class-method-receiver-not-named-cls
    def __init_subclass__(self, default_name, **kwargs):
        ...

    @classmethod
    # snapshot: class-method-receiver-not-named-cls
    def badAllowed(self, x, /, other):
        ...

    @classmethod
    # error: [class-method-receiver-not-named-cls] "First argument of a class method should be named `cls`"
    def stillBad(self, x, /, other):
        ...
```

```snapshot
error[N804]: First argument of a class method should be named `cls`
 --> src/mdtest_snippet.py:6:27
  |
6 |     def __init_subclass__(self, default_name, **kwargs):
  |                           ^^^^
help: Rename `self` to `cls`
  |
5 |     # snapshot: class-method-receiver-not-named-cls
  -     def __init_subclass__(self, default_name, **kwargs):
6 +     def __init_subclass__(cls, default_name, **kwargs):
7 |         ...
  |
note: This is an unsafe fix and may change runtime behavior


error[N804]: First argument of a class method should be named `cls`
  --> src/mdtest_snippet.py:11:20
   |
11 |     def badAllowed(self, x, /, other):
   |                    ^^^^
help: Rename `self` to `cls`
   |
10 |     # snapshot: class-method-receiver-not-named-cls
   -     def badAllowed(self, x, /, other):
11 +     def badAllowed(cls, x, /, other):
12 |         ...
   |
note: This is an unsafe fix and may change runtime behavior
```

Methods on an `ABCMeta` subclass are treated as class methods as well.

```py
class MetaClass(ABCMeta):
    # snapshot: class-method-receiver-not-named-cls
    def badAllowed(self):
        pass

    # error: [class-method-receiver-not-named-cls] "First argument of a class method should be named `cls`"
    def stillBad(self):
        pass

```

```snapshot
error[N804]: First argument of a class method should be named `cls`
  --> src/mdtest_snippet.py:20:20
   |
20 |     def badAllowed(self):
   |                    ^^^^
help: Rename `self` to `cls`
   |
19 |     # snapshot: class-method-receiver-not-named-cls
   -     def badAllowed(self):
20 +     def badAllowed(cls):
21 |         pass
   |
note: This is an unsafe fix and may change runtime behavior
```
