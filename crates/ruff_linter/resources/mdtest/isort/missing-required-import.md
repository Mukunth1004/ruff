# `missing-required-import` (`I002`)

```toml
target-version = "py315"
src = ["."]
lint.select = ["I002"]
lint.isort.required-imports = ["from __future__ import annotations"]
```

## Relative future import

A relative import from `.__future__` does not satisfy a required absolute future import.

`required_imports/relative_future_import.py`:

```py
from .__future__ import division  # snapshot: missing-required-import

```

```snapshot
error[I002]: Missing required import: `from __future__ import annotations`
--> src/required_imports/relative_future_import.py:1:1
help: Insert required import: `from __future__ import annotations`
  |
1 + from __future__ import annotations
2 | from .__future__ import division  # snapshot: missing-required-import
  |
```

## Required ordinary imports

```toml
target-version = "py315"
src = ["."]
lint.select = ["I002"]
lint.isort.required-imports = ["import this"]
```

A required ordinary import is inserted after future imports.

### With a module docstring

The module docstring remains before both imports.

`required_imports/docstring_future_import.py`:

```py
"a docstring"  # snapshot: missing-required-import
from __future__ import annotations
# EOF

```

```snapshot
error[I002]: Missing required import: `import this`
--> src/required_imports/docstring_future_import.py:1:1
help: Insert required import: `import this`
  |
2 | from __future__ import annotations
3 + import this
4 | # EOF
  |
```

### Without a module docstring

The same insertion order applies when the future import is the first statement.

`required_imports/future_import.py`:

```py
from __future__ import annotations  # snapshot: missing-required-import
# EOF

```

```snapshot
error[I002]: Missing required import: `import this`
--> src/required_imports/future_import.py:1:1
help: Insert required import: `import this`
  |
1 | from __future__ import annotations  # snapshot: missing-required-import
2 + import this
3 | # EOF
  |
```
