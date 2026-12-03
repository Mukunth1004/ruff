# `future-annotations-in-stub` (`PYI044`)

```toml
target-version = "py315"
lint.select = ["PYI044"]
```

## Multiple future features

Stubs do not need the `annotations` future feature. When another future feature is imported on the
same line, the safe fix removes only `annotations` and preserves the trailing comment. Importing the
other feature by itself is accepted.

<!-- fmt:off -->

```pyi
from __future__ import annotations, with_statement # snapshot: future-annotations-in-stub
from __future__ import with_statement

```

```snapshot
error[PYI044]: `from __future__ import annotations` has no effect in stub files, since type checkers automatically treat stubs as having those semantics
 --> src/mdtest_snippet.pyi:1:1
  |
1 | from __future__ import annotations, with_statement # snapshot: future-annotations-in-stub
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `from __future__ import annotations`
  |
  - from __future__ import annotations, with_statement # snapshot: future-annotations-in-stub
1 + from __future__ import with_statement # snapshot: future-annotations-in-stub
2 | from __future__ import with_statement
  |
```

<!-- fmt:on -->
