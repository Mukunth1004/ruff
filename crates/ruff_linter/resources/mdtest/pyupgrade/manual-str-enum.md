# `manual-str-enum` (`UP042`)

```toml
target-version = "py315"
lint.select = ["UP042"]
```

## String enum bases

<!-- fmt:off -->

A class inheriting from both `str` and `enum.Enum` can inherit from `enum.StrEnum` instead. The fix is unsafe.

```py
from enum import Enum


# snapshot: manual-str-enum
class A(str, Enum): ...


```

```snapshot
error[UP042]: Class A inherits from both `str` and `enum.Enum`
 --> src/mdtest_snippet.py:5:7
  |
5 | class A(str, Enum): ...
  |       ^
help: Inherit from `enum.StrEnum`
  |
  - from enum import Enum
1 + from enum import Enum, StrEnum
2 |
3 |
4 | # snapshot: manual-str-enum
  - class A(str, Enum): ...
5 + class A(StrEnum): ...
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The reversed base order has the same replacement.

```py
# error: 7 [manual-str-enum] "Class B inherits from both `str` and `enum.Enum`"
class B(Enum, str): ...


```

When other base classes are present, Ruff reports the class without offering a fix.

```py
# snapshot: manual-str-enum
class D(int, str, Enum): ...


```

```snapshot
error[UP042]: Class D inherits from both `str` and `enum.Enum`
  --> src/mdtest_snippet.py:13:7
   |
13 | class D(int, str, Enum): ...
   |       ^
help: Inherit from `enum.StrEnum`
```

The additional-base case is also reported when `str` comes first.

```py
# error: 7 [manual-str-enum] "Class E inherits from both `str` and `enum.Enum`"
class E(str, int, Enum): ...

```

<!-- fmt:on -->
