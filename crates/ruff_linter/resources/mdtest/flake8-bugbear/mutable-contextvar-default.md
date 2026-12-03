# `mutable-contextvar-default` (`B039`)

```toml
target-version = "py315"
lint.select = ["B039"]
```

## Mutable defaults

A `ContextVar` default is shared by contexts that have not set a value. Immutable literals and
recognized immutable constructors are not reported.

<!-- fmt:off -->

```py
from contextvars import ContextVar
from types import MappingProxyType
import re
import collections
import time
ContextVar("cv")
ContextVar("cv", default=())
ContextVar("cv", default=(1, 2, 3))
ContextVar("cv", default="foo")
ContextVar("cv", default=tuple())
ContextVar("cv", default=frozenset())
ContextVar("cv", default=MappingProxyType({}))
ContextVar("cv", default=re.compile("foo"))
ContextVar("cv", default=float(1))
ContextVar("cv", default=frozenset[str]())
ContextVar[frozenset[str]]("cv", default=frozenset[str]())

```

<!-- fmt:on -->

Mutable literals, comprehensions and constructor calls are reported. The range covers the default
expression, including a parameterized constructor.

<!-- fmt:off -->

```py
ContextVar("cv", default=[])  # snapshot: mutable-contextvar-default
ContextVar("cv", default={})  # snapshot: mutable-contextvar-default
ContextVar("cv", default=list())  # snapshot: mutable-contextvar-default
ContextVar("cv", default=set())  # error: [mutable-contextvar-default] "Do not use mutable data structures for `ContextVar` defaults"
ContextVar("cv", default=dict())  # error: [mutable-contextvar-default] "Do not use mutable data structures for `ContextVar` defaults"
ContextVar("cv", default=[char for char in "foo"])  # snapshot: mutable-contextvar-default
ContextVar("cv", default={char for char in "foo"})  # snapshot: mutable-contextvar-default
ContextVar("cv", default={char: idx for idx, char in enumerate("foo")})  # snapshot: mutable-contextvar-default
ContextVar("cv", default=collections.deque())  # snapshot: mutable-contextvar-default
ContextVar("cv", default=set[str]())  # snapshot: mutable-contextvar-default
ContextVar[set[str]]("cv", default=set[str]())  # snapshot: mutable-contextvar-default

```

```snapshot
error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:18:26
   |
18 | ContextVar("cv", default=[])  # snapshot: mutable-contextvar-default
   |                          ^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:19:26
   |
19 | ContextVar("cv", default={})  # snapshot: mutable-contextvar-default
   |                          ^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:20:26
   |
20 | ContextVar("cv", default=list())  # snapshot: mutable-contextvar-default
   |                          ^^^^^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:23:26
   |
23 | ContextVar("cv", default=[char for char in "foo"])  # snapshot: mutable-contextvar-default
   |                          ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:24:26
   |
24 | ContextVar("cv", default={char for char in "foo"})  # snapshot: mutable-contextvar-default
   |                          ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:25:26
   |
25 | ContextVar("cv", default={char: idx for idx, char in enumerate("foo")})  # snapshot: mutable-contextvar-default
   |                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:26:26
   |
26 | ContextVar("cv", default=collections.deque())  # snapshot: mutable-contextvar-default
   |                          ^^^^^^^^^^^^^^^^^^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:27:26
   |
27 | ContextVar("cv", default=set[str]())  # snapshot: mutable-contextvar-default
   |                          ^^^^^^^^^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:28:36
   |
28 | ContextVar[set[str]]("cv", default=set[str]())  # snapshot: mutable-contextvar-default
   |                                    ^^^^^^^^^^
help: Replace with `None`; initialize with `.set()``
```

<!-- fmt:on -->

Calls without a recognized immutable result are reported, including user-defined functions and
`time.time`. The known frozen-dictionary constructors are left unchanged.

<!-- fmt:off -->

```py
def bar() -> list[int]:
    return [1, 2, 3]

ContextVar("cv", default=bar())  # snapshot: mutable-contextvar-default
ContextVar("cv", default=time.time())  # snapshot: mutable-contextvar-default

def baz(): ...
ContextVar("cv", default=baz())  # error: [mutable-contextvar-default] "Do not use mutable data structures for `ContextVar` defaults"


ContextVar("cv", default=frozendict())
ContextVar("cv", default=frozendict.fromkeys(""))

```

```snapshot
error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:33:26
   |
33 | ContextVar("cv", default=bar())  # snapshot: mutable-contextvar-default
   |                          ^^^^^
help: Replace with `None`; initialize with `.set()``


error[B039]: Do not use mutable data structures for `ContextVar` defaults
  --> src/mdtest_snippet.py:34:26
   |
34 | ContextVar("cv", default=time.time())  # snapshot: mutable-contextvar-default
   |                          ^^^^^^^^^^^
help: Replace with `None`; initialize with `.set()``
```

<!-- fmt:on -->

## Additional immutable calls

The immutable-call list can be extended. `fastapi.Query` is then exempt, while an unrelated
`Depends` call is still reported.

```toml
target-version = "py315"
lint.select = ["B039"]
lint.flake8-bugbear.extend-immutable-calls = ["fastapi.Query"]
```

<!-- fmt:off -->

```py
from contextvars import ContextVar

from fastapi import Query
ContextVar("cv", default=Query(None))

from something_else import Depends
ContextVar("cv", default=Depends())  # snapshot: mutable-contextvar-default

```

```snapshot
error[B039]: Do not use mutable data structures for `ContextVar` defaults
 --> src/mdtest_snippet.py:7:26
  |
7 | ContextVar("cv", default=Depends())  # snapshot: mutable-contextvar-default
  |                          ^^^^^^^^^
help: Replace with `None`; initialize with `.set()``
```

<!-- fmt:on -->
