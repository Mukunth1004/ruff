# Unused submodule imports in preview (`F401`)

```toml
target-version = "py315"
lint.select = ["F401"]
lint.preview = true
```

## Multiple unused submodules

Each unused package or submodule import is reported separately.

`f401_preview_submodule.py`:

```py

# snapshot: unused-import
import a
# snapshot: unused-import
import a.b
# snapshot: unused-import
import a.c
```

```snapshot
error[F401]: `a` imported but unused
 --> src/f401_preview_submodule.py:3:8
  |
3 | import a
  |        ^
help: Remove unused import: `a`
  |
2 | # snapshot: unused-import
  - import a
3 | # snapshot: unused-import
  |


error[F401]: `a.b` imported but unused
 --> src/f401_preview_submodule.py:5:8
  |
5 | import a.b
  |        ^^^
help: Remove unused import: `a.b`
  |
4 | # snapshot: unused-import
  - import a.b
5 | # snapshot: unused-import
  |


error[F401]: `a.c` imported but unused
 --> src/f401_preview_submodule.py:7:8
  |
7 | import a.c
  |        ^^^
help: Remove unused import: `a.c`
  |
6 | # snapshot: unused-import
  - import a.c
  |
```

## Top-level member access

Using a top-level member does not use the separately imported submodule.

`f401_preview_submodule.py`:

```py

import a
# snapshot: unused-import
import a.b
a.foo()
```

```snapshot
error[F401]: `a.b` imported but unused
 --> src/f401_preview_submodule.py:4:8
  |
4 | import a.b
  |        ^^^
help: Remove unused import: `a.b`
  |
3 | # snapshot: unused-import
  - import a.b
4 | a.foo()
  |
```

## Repeated top-level member access

Using multiple top-level members still leaves the submodule unused.

`f401_preview_submodule.py`:

```py

import a
# snapshot: unused-import
import a.b
a.foo()
a.bar()
```

```snapshot
error[F401]: `a.b` imported but unused
 --> src/f401_preview_submodule.py:4:8
  |
4 | import a.b
  |        ^^^
help: Remove unused import: `a.b`
  |
3 | # snapshot: unused-import
  - import a.b
4 | a.foo()
  |
```

## Access before a later import

When the package is used between imports, preview falls back to stable handling and neither import
is reported.

`f401_preview_submodule.py`:

```py

import a
a.foo()
import a.b
```

## Redefinition before a later import

The same fallback applies when the package is reassigned before the later import.

`f401_preview_submodule.py`:

```py

import a
a.foo()
a = 1
import a.b
```

## Redefinition after a later import

Reassigning the package after the later import also leaves both imports accepted.

`f401_preview_submodule.py`:

```py

import a
a.foo()
import a.b
a = 1
```

## Exported package

An entry in `__all__` exports the package binding.

`f401_preview_submodule.py`:

```py

import a
# snapshot: unused-import
import a.b
__all__ = ["a"]
```

```snapshot
error[F401]: `a.b` imported but unused
 --> src/f401_preview_submodule.py:4:8
  |
4 | import a.b
  |        ^^^
help: Remove unused import: `a.b`
  |
3 | # snapshot: unused-import
  - import a.b
4 | __all__ = ["a"]
  |
```

## Top-level access with two submodules

The first submodule import provides the package binding used by `a.foo()`. The later submodule import
is unused.

`f401_preview_submodule.py`:

```py

import a.c
# snapshot: unused-import
import a.b
a.foo()
```

```snapshot
error[F401]: `a.b` imported but unused
 --> src/f401_preview_submodule.py:4:8
  |
4 | import a.b
  |        ^^^
help: Remove unused import: `a.b`
  |
3 | # snapshot: unused-import
  - import a.b
4 | a.foo()
  |
```

## Submodules at different depths

When submodule paths have different depths, the later import is still unused.

`f401_preview_submodule.py`:

```py

import a.c
# snapshot: unused-import
import a.b.d
a.foo()
```

```snapshot
error[F401]: `a.b.d` imported but unused
 --> src/f401_preview_submodule.py:4:8
  |
4 | import a.b.d
  |        ^^^^^
help: Remove unused import: `a.b.d`
  |
3 | # snapshot: unused-import
  - import a.b.d
4 | a.foo()
  |
```

## Separate function scope

The function uses its local package binding, leaving the module-level import unused.

`f401_preview_submodule.py`:

```py

# snapshot: unused-import
import a
def foo():
    import a.b
    a.foo()
```

```snapshot
error[F401]: `a` imported but unused
 --> src/f401_preview_submodule.py:3:8
  |
3 | import a
  |        ^
help: Remove unused import: `a`
  |
2 | # snapshot: unused-import
  - import a
3 | def foo():
  |
```

## Submodule access between imports

Using the submodule attribute before the later import is accepted.

`f401_preview_submodule.py`:

```py

import a
a.b
import a.b
```

## Package access between imports

Using the package name between imports is accepted as well.

`f401_preview_submodule.py`:

```py

import a.b
a
import a
```

## Imports in one branch

Within one conditional branch, using the package does not use a later submodule import.

`f401_preview_submodule.py`:

```py

if cond:
    import a
    # snapshot: unused-import
    import a.b
    a.foo()

```

```snapshot
error[F401]: `a.b` imported but unused
 --> src/f401_preview_submodule.py:5:12
  |
5 |     import a.b
  |            ^^^
help: Remove unused import: `a.b`
  |
4 |     # snapshot: unused-import
  -     import a.b
5 |     a.foo()
  |
```

## Imports in alternative branches

The attempted import and fallback package binding in the exception handler are accepted.

`f401_preview_submodule.py`:

```py

try:
    import a.b.c
except ImportError:
    import argparse
    import a
    a.b = argparse.Namespace()

```

## Conditional submodule import

Unused submodules are reported both at module scope and inside the conditional.

`f401_preview_submodule.py`:

```py

# snapshot: unused-import
import mlflow.pyfunc.loaders.chat_agent
# snapshot: unused-import
import mlflow.pyfunc.loaders.chat_model
# snapshot: unused-import
import mlflow.pyfunc.loaders.code_model
from mlflow.utils.pydantic_utils import IS_PYDANTIC_V2_OR_NEWER

if IS_PYDANTIC_V2_OR_NEWER:
    # snapshot: unused-import
    import mlflow.pyfunc.loaders.responses_agent

```

```snapshot
error[F401]: `mlflow.pyfunc.loaders.chat_agent` imported but unused
 --> src/f401_preview_submodule.py:3:8
  |
3 | import mlflow.pyfunc.loaders.chat_agent
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused import: `mlflow.pyfunc.loaders.chat_agent`
  |
2 | # snapshot: unused-import
  - import mlflow.pyfunc.loaders.chat_agent
3 | # snapshot: unused-import
  |


error[F401]: `mlflow.pyfunc.loaders.chat_model` imported but unused
 --> src/f401_preview_submodule.py:5:8
  |
5 | import mlflow.pyfunc.loaders.chat_model
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused import: `mlflow.pyfunc.loaders.chat_model`
  |
4 | # snapshot: unused-import
  - import mlflow.pyfunc.loaders.chat_model
5 | # snapshot: unused-import
  |


error[F401]: `mlflow.pyfunc.loaders.code_model` imported but unused
 --> src/f401_preview_submodule.py:7:8
  |
7 | import mlflow.pyfunc.loaders.code_model
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused import: `mlflow.pyfunc.loaders.code_model`
  |
6 | # snapshot: unused-import
  - import mlflow.pyfunc.loaders.code_model
7 | from mlflow.utils.pydantic_utils import IS_PYDANTIC_V2_OR_NEWER
  |


error[F401]: `mlflow.pyfunc.loaders.responses_agent` imported but unused
  --> src/f401_preview_submodule.py:12:12
   |
12 |     import mlflow.pyfunc.loaders.responses_agent
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused import: `mlflow.pyfunc.loaders.responses_agent`
   |
11 |     # snapshot: unused-import
   -     import mlflow.pyfunc.loaders.responses_agent
12 +     pass
   |
```
