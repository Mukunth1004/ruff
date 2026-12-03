# `non-pep585-annotation` (`UP006`)

```toml
target-version = "py315"
lint.select = ["UP006"]
```

## Collection annotations

Deprecated `typing` collection aliases can use their supported builtin or `collections` equivalents.

<!-- fmt:off -->

```py
import typing


# snapshot: non-pep585-annotation
def f(x: typing.List[str]) -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `typing.List` for type annotation
 --> src/mdtest_snippet.py:5:10
  |
5 | def f(x: typing.List[str]) -> None:
  |          ^^^^^^^^^^^
help: Replace with `list`
  |
4 | # snapshot: non-pep585-annotation
  - def f(x: typing.List[str]) -> None:
5 + def f(x: list[str]) -> None:
6 |     ...
  |
```

Direct and aliased imports resolve to the same builtin replacement.

```py
from typing import List


# snapshot: non-pep585-annotation
def f(x: List[str]) -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:13:10
   |
13 | def f(x: List[str]) -> None:
   |          ^^^^
help: Replace with `list`
   |
12 | # snapshot: non-pep585-annotation
   - def f(x: List[str]) -> None:
13 + def f(x: list[str]) -> None:
14 |     ...
   |
```

```py
import typing as t


# snapshot: non-pep585-annotation
def f(x: t.List[str]) -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `t.List` for type annotation
  --> src/mdtest_snippet.py:21:10
   |
21 | def f(x: t.List[str]) -> None:
   |          ^^^^^^
help: Replace with `list`
   |
20 | # snapshot: non-pep585-annotation
   - def f(x: t.List[str]) -> None:
21 + def f(x: list[str]) -> None:
22 |     ...
   |
```

```py
from typing import List as IList


# snapshot: non-pep585-annotation
def f(x: IList[str]) -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `IList` for type annotation
  --> src/mdtest_snippet.py:29:10
   |
29 | def f(x: IList[str]) -> None:
   |          ^^^^^
help: Replace with `list`
   |
28 | # snapshot: non-pep585-annotation
   - def f(x: IList[str]) -> None:
29 + def f(x: list[str]) -> None:
30 |     ...
   |
```

Quoted, raw, and triple-quoted annotations preserve their string delimiters.

```py
# snapshot: non-pep585-annotation
def f(x: "List[str]") -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:34:11
   |
34 | def f(x: "List[str]") -> None:
   |           ^^^^
help: Replace with `list`
   |
33 | # snapshot: non-pep585-annotation
   - def f(x: "List[str]") -> None:
34 + def f(x: "list[str]") -> None:
35 |     ...
   |
```

```py
# snapshot: non-pep585-annotation
def f(x: r"List[str]") -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:39:12
   |
39 | def f(x: r"List[str]") -> None:
   |            ^^^^
help: Replace with `list`
   |
38 | # snapshot: non-pep585-annotation
   - def f(x: r"List[str]") -> None:
39 + def f(x: r"list[str]") -> None:
40 |     ...
   |
```

```py
# snapshot: non-pep585-annotation
def f(x: """List[str]""") -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:44:13
   |
44 | def f(x: """List[str]""") -> None:
   |             ^^^^
help: Replace with `list`
   |
43 | # snapshot: non-pep585-annotation
   - def f(x: """List[str]""") -> None:
44 + def f(x: """list[str]""") -> None:
45 |     ...
   |
```

Ruff reports an implicitly concatenated annotation without offering a fix when it cannot identify a single editable token.

```py
# snapshot: non-pep585-annotation
def f(x: "Li" "st[str]") -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:49:10
   |
49 | def f(x: "Li" "st[str]") -> None:
   |          ^^^^^^^^^^^^^^
help: Replace with `list`
```

Nested annotations can report their outer and inner aliases independently.

```py
# snapshot: non-pep585-annotation
# snapshot: non-pep585-annotation
def f(x: "List['List[str]']") -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:55:11
   |
55 | def f(x: "List['List[str]']") -> None:
   |           ^^^^
help: Replace with `list`
   |
54 | # snapshot: non-pep585-annotation
   - def f(x: "List['List[str]']") -> None:
55 + def f(x: "list['List[str]']") -> None:
56 |     ...
   |


error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:55:17
   |
55 | def f(x: "List['List[str]']") -> None:
   |                 ^^^^
help: Replace with `list`
   |
54 | # snapshot: non-pep585-annotation
   - def f(x: "List['List[str]']") -> None:
55 + def f(x: "List['list[str]']") -> None:
56 |     ...
   |
```

```py
# snapshot: non-pep585-annotation
# snapshot: non-pep585-annotation
def f(x: "List['Li' 'st[str]']") -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:61:11
   |
61 | def f(x: "List['Li' 'st[str]']") -> None:
   |           ^^^^
help: Replace with `list`
   |
60 | # snapshot: non-pep585-annotation
   - def f(x: "List['Li' 'st[str]']") -> None:
61 + def f(x: "list['Li' 'st[str]']") -> None:
62 |     ...
   |


error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:61:16
   |
61 | def f(x: "List['Li' 'st[str]']") -> None:
   |                ^^^^^^^^^^^^^^
help: Replace with `list`
```

```py
# snapshot: non-pep585-annotation
# error: 10 [non-pep585-annotation] "Use `list` instead of `List` for type annotation"
def f(x: "Li" "st['List[str]']") -> None:
    ...


```

```snapshot
error[UP006]: Use `list` instead of `List` for type annotation
  --> src/mdtest_snippet.py:67:10
   |
67 | def f(x: "Li" "st['List[str]']") -> None:
   |          ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `list`
```

Aliases for `deque` and `defaultdict` require an import from `collections`.

```py
# snapshot: non-pep585-annotation
def f(x: typing.Deque[str]) -> None:
    ...


```

```snapshot
error[UP006]: Use `collections.deque` instead of `typing.Deque` for type annotation
  --> src/mdtest_snippet.py:72:10
   |
72 | def f(x: typing.Deque[str]) -> None:
   |          ^^^^^^^^^^^^
help: Replace with `collections.deque`
   |
25 | from typing import List as IList
26 + from collections import deque
27 |
--------------------------------------------------------------------------------
72 | # snapshot: non-pep585-annotation
   - def f(x: typing.Deque[str]) -> None:
73 + def f(x: deque[str]) -> None:
74 |     ...
   |
```

```py
# snapshot: non-pep585-annotation
def f(x: typing.DefaultDict[str, str]) -> None:
    ...

```

```snapshot
error[UP006]: Use `collections.defaultdict` instead of `typing.DefaultDict` for type annotation
  --> src/mdtest_snippet.py:77:10
   |
77 | def f(x: typing.DefaultDict[str, str]) -> None:
   |          ^^^^^^^^^^^^^^^^^^
help: Replace with `collections.defaultdict`
   |
25 | from typing import List as IList
26 + from collections import defaultdict
27 |
--------------------------------------------------------------------------------
77 | # snapshot: non-pep585-annotation
   - def f(x: typing.DefaultDict[str, str]) -> None:
78 + def f(x: defaultdict[str, str]) -> None:
79 |     ...
   |
```

<!-- fmt:on -->

## Conditional import with postponed annotations

With postponed annotations, Ruff reuses the `defaultdict` import guarded by `TYPE_CHECKING`.

<!-- fmt:off -->

```py
from __future__ import annotations

import typing

if typing.TYPE_CHECKING:
    from collections import defaultdict


# snapshot: non-pep585-annotation
def f(x: typing.DefaultDict[str, str]) -> None:
    ...

```

```snapshot
error[UP006]: Use `collections.defaultdict` instead of `typing.DefaultDict` for type annotation
  --> src/mdtest_snippet.py:10:10
   |
10 | def f(x: typing.DefaultDict[str, str]) -> None:
   |          ^^^^^^^^^^^^^^^^^^
help: Replace with `collections.defaultdict`
   |
9  | # snapshot: non-pep585-annotation
   - def f(x: typing.DefaultDict[str, str]) -> None:
10 + def f(x: defaultdict[str, str]) -> None:
11 |     ...
   |
```

<!-- fmt:on -->

## Conditional import without postponed annotations

Ruff also reuses the guarded import for an unquoted annotation without postponed evaluation.

<!-- fmt:off -->

```py
import typing

if typing.TYPE_CHECKING:
    from collections import defaultdict


# snapshot: non-pep585-annotation
def f(x: typing.DefaultDict[str, str]) -> None:
    ...

```

```snapshot
error[UP006]: Use `collections.defaultdict` instead of `typing.DefaultDict` for type annotation
 --> src/mdtest_snippet.py:8:10
  |
8 | def f(x: typing.DefaultDict[str, str]) -> None:
  |          ^^^^^^^^^^^^^^^^^^
help: Replace with `collections.defaultdict`
  |
7 | # snapshot: non-pep585-annotation
  - def f(x: typing.DefaultDict[str, str]) -> None:
8 + def f(x: defaultdict[str, str]) -> None:
9 |     ...
  |
```

<!-- fmt:on -->

## Quoted annotation with a conditional import

The same guarded import is used inside a quoted annotation, leaving the quotes intact.

<!-- fmt:off -->

```py
import typing

if typing.TYPE_CHECKING:
    from collections import defaultdict


# snapshot: non-pep585-annotation
def f(x: "typing.DefaultDict[str, str]") -> None:
    ...

```

```snapshot
error[UP006]: Use `collections.defaultdict` instead of `typing.DefaultDict` for type annotation
 --> src/mdtest_snippet.py:8:11
  |
8 | def f(x: "typing.DefaultDict[str, str]") -> None:
  |           ^^^^^^^^^^^^^^^^^^
help: Replace with `collections.defaultdict`
  |
7 | # snapshot: non-pep585-annotation
  - def f(x: "typing.DefaultDict[str, str]") -> None:
8 + def f(x: "defaultdict[str, str]") -> None:
9 |     ...
  |
```

<!-- fmt:on -->
