# `private-member-access` (`SLF001`)

```toml
target-version = "py315"
lint.select = ["SLF001"]
```

## Instances and aliases of the current class

Instances created from the current class or annotated with that class may access its private
members, including generic and `Annotated` forms ([#9022](https://github.com/astral-sh/ruff/issues/9022)).

<!-- fmt:off -->

```py
from __future__ import annotations

from typing import Annotated


class Lorem[T]:
    def f(self):
        lorem_1 = Lorem()
        lorem_1._value = 1  # fine

        lorem_2 = Lorem[bytes]()
        lorem_2._value = 1  # fine


class Ipsum:
    def __new__(cls):
        instance = super().__new__(cls)
        instance._value = 1  # fine


class Dolor[T]:
    def f(
        self,
        a: Dolor,
        b: Dolor[int],
        c: Annotated[Dolor, ...],
        d: Annotated[Dolor[str], ...]
    ):
        a._value = 1  # fine
        b._value = 1  # fine
        c._value = 1  # fine
        d._value = 1  # fine

    @classmethod
    def m(cls):
        instance = cls()
        instance._value = 1  # fine


class M(type):
    @classmethod
    def f(mcs):
        cls = mcs()
        cls._value = 1

```

<!-- fmt:on -->

Aliases of the receiver and parameters annotated with `Self` are accepted. A local variable named
`self` inside a static method is not an instance receiver
([#24140](https://github.com/astral-sh/ruff/issues/24140)).

<!-- fmt:off -->

```py
from typing import Annotated, Self

class Sit:
    def __init__(self, x: int) -> None:
        self._x = x

    def f(self) -> None:
        this = self
        print(this._x)  # fine (assigned from self)

    def g(self, other: Self) -> None:
        print(other._x)  # fine (annotated as Self)

    def h(self, other: Annotated[Self, "meta"]) -> None:
        print(other._x)  # fine (Annotated[Self, ...])

    @staticmethod
    def s() -> None:
        self = object()
        alias = self
        print(alias._x)  # snapshot: private-member-access

```

```snapshot
error[SLF001]: Private member accessed: `_x`
  --> src/mdtest_snippet.py:66:15
   |
66 |         print(alias._x)  # snapshot: private-member-access
   |               ^^^^^^^^
```

<!-- fmt:on -->

Instances produced by the builtin `object.__new__` are recognized. Calling `object` with arguments
or shadowing the builtin does not qualify ([#28989](https://github.com/astral-sh/ruff/issues/28989)).

<!-- fmt:off -->

```py
class Amet:
    def __new__(cls):
        instance = object().__new__(cls)
        instance._value = 1  # fine

    def __new__(cls):
        instance = object.__new__(cls)
        instance._value = 1  # fine

    @classmethod
    def m(cls):
        instance = object.__new__(Amet)
        instance._value = 1  # fine

    def __new__(cls):
        instance = object(1).__new__(cls)
        instance._value = 1  # snapshot: private-member-access

    def __new__(cls):
        object = Lorem
        instance = object.__new__(cls)
        instance._value = 1  # error: [private-member-access] "Private member accessed: `_value`"

```

```snapshot
error[SLF001]: Private member accessed: `_value`
  --> src/mdtest_snippet.py:84:9
   |
84 |         instance._value = 1  # snapshot: private-member-access
   |         ^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

## Receiver-like names

Receiver parameters can use names other than `self` or `cls`. The conventional names `self`, `cls`,
and `mcs` are also accepted in the other binding contexts shown below.

<!-- fmt:off -->

```py
class C:
    def non_self_named_method_receiver(this):
        this._x = 0  # fine

    @classmethod
    def non_self_named_classmethod_receiver(that):
        return that._x  # fine

    def non_receiver_named_self_parameter(this, self):
        self._x = 1  # fine

    @classmethod
    def classmethod_named_self(self):
        return self._x  # fine

    @staticmethod
    def staticmethod_named_self(self):
        return self._x  # fine


def top_level_self_parameter(self):
    return self._x  # fine


def local_self_binding():
    self = C()
    return self._x  # fine


self = C()


def global_self_binding():
    return self._x  # fine


def top_level_cls_parameter(cls):
    return cls._x  # fine


def local_mcs_binding():
    mcs = C
    return mcs._x  # fine

```

<!-- fmt:on -->

## Custom ignored names

```toml
target-version = "py315"
lint.select = ["SLF001"]
lint.flake8-self.ignore-names = ["_meta"]
```

Custom ignored names replace the defaults: `_meta` is accepted, while `_asdict` and `_bar` are
reported.

<!-- fmt:off -->

```py
def foo(obj):
    obj._meta  # OK

```

<!-- fmt:on -->

<!-- fmt:off -->

```py
def foo(obj):
    obj._asdict  # snapshot: private-member-access

```

```snapshot
error[SLF001]: Private member accessed: `_asdict`
 --> src/mdtest_snippet.py:5:5
  |
5 |     obj._asdict  # snapshot: private-member-access
  |     ^^^^^^^^^^^
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
def foo(obj):
    obj._bar  # error: [private-member-access] "Private member accessed: `_bar`"

```

<!-- fmt:on -->

## Custom method decorators

```toml
target-version = "py315"
lint.select = ["SLF001"]
lint.pep8-naming.classmethod-decorators = ["custom_classmethod"]
lint.pep8-naming.staticmethod-decorators = ["custom_staticmethod"]
```

A configured classmethod decorator makes the first parameter a receiver. A configured staticmethod
decorator does not, so accessing a private member through its parameter is reported.

<!-- fmt:off -->

```py
def custom_classmethod(func):
    return classmethod(func)


def custom_staticmethod(func):
    return staticmethod(func)


class C:
    def ok(this):
        return this._x  # fine

    @custom_classmethod
    def ok_classmethod(this):
        return this._x  # fine

    @custom_staticmethod
    def bad_staticmethod(this):
        return this._x  # snapshot: private-member-access

```

```snapshot
error[SLF001]: Private member accessed: `_x`
  --> src/mdtest_snippet.py:19:16
   |
19 |         return this._x  # snapshot: private-member-access
   |                ^^^^^^^
```

<!-- fmt:on -->
