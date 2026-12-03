# `suppressible-exception` (`SIM105`)

```toml
target-version = "py315"
lint.select = ["SIM105"]
```

## Add an import after an existing import

A `try`/`except` that only suppresses an exception can be replaced with `contextlib.suppress`. The
unsafe fix adds the import after the existing import.

<!-- fmt:off -->

```py
"""Case: There's a random import, so it should add `contextlib` after it."""
import math

# snapshot: suppressible-exception
try:
    math.sqrt(-1)
except ValueError:
    pass

```

```snapshot
error[SIM105]: Use `contextlib.suppress(ValueError)` instead of `try`-`except`-`pass`
 --> src/mdtest_snippet.py:5:1
  |
5 | / try:
6 | |     math.sqrt(-1)
7 | | except ValueError:
8 | |     pass
  | |________^
help: Replace `try`-`except`-`pass` with `with contextlib.suppress(ValueError): ...`
  |
2 | import math
3 + import contextlib
4 |
5 | # snapshot: suppressible-exception
  - try:
6 + with contextlib.suppress(ValueError):
7 |     math.sqrt(-1)
  - except ValueError:
  -     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Reuse an existing import

When `contextlib` is already imported before the handler, the unsafe fix reuses it.

<!-- fmt:off -->

```py
"""Case: `contextlib` already imported."""
import contextlib


def foo():
    pass


# snapshot: suppressible-exception
try:
    foo()
except ValueError:
    pass

```

```snapshot
error[SIM105]: Use `contextlib.suppress(ValueError)` instead of `try`-`except`-`pass`
  --> src/mdtest_snippet.py:10:1
   |
10 | / try:
11 | |     foo()
12 | | except ValueError:
13 | |     pass
   | |________^
help: Replace `try`-`except`-`pass` with `with contextlib.suppress(ValueError): ...`
   |
9  | # snapshot: suppressible-exception
   - try:
10 + with contextlib.suppress(ValueError):
11 |     foo()
   - except ValueError:
   -     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Import after the use

Ruff reports the handler but offers no fix when `contextlib` is imported later in the file.

<!-- fmt:off -->

```py
"""Case: `contextlib` is imported after the call site."""


def foo():
    pass


def bar():
    # snapshot: suppressible-exception
    try:
        foo()
    except ValueError:
        pass


import contextlib

```

```snapshot
error[SIM105]: Use `contextlib.suppress(ValueError)` instead of `try`-`except`-`pass`
  --> src/mdtest_snippet.py:10:5
   |
10 | /     try:
11 | |         foo()
12 | |     except ValueError:
13 | |         pass
   | |____________^
help: Replace `try`-`except`-`pass` with `with contextlib.suppress(ValueError): ...`
```

<!-- fmt:on -->
