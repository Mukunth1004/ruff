# First-party imports with future annotations (`TC001`)

```toml
target-version = "py315"
lint.select = ["TC001"]
lint.future-annotations = true
lint.flake8-type-checking.quote-annotations = true
```

With future annotations enabled, a first-party import used only for annotations can be deferred.

## Existing future import

An existing future import remains in place while the relative member import becomes lazy.

`flake8_type_checking/TC001_future_present.py`:

```py
from __future__ import annotations

# snapshot: typing-only-first-party-import
from . import first_party


def f(x: first_party.foo): ...

```

```snapshot
error[TC001]: Make application import `.first_party` lazy
 --> src/flake8_type_checking/TC001_future_present.py:4:15
  |
4 | from . import first_party
  |               ^^^^^^^^^^^
help: Convert to a lazy import (or move into a type-checking block)
  |
3 | # snapshot: typing-only-first-party-import
  - from . import first_party
4 + lazy from . import first_party
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```
