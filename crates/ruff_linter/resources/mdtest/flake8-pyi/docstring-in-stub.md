# `docstring-in-stub` (`PYI021`)

```toml
target-version = "py315"
lint.select = ["PYI021"]
```

## Class docstring with a comment

Ruff reports docstrings in stub classes. Removing this docstring leaves its trailing comment in place;
Ruff marks the fix as unsafe.

```pyi
class Qux:
    """qux"""  # snapshot: docstring-in-stub

    def __init__(self) -> None: ...

```

```snapshot
error[PYI021]: Docstrings should not be included in stubs
 --> src/mdtest_snippet.pyi:2:5
  |
2 |     """qux"""  # snapshot: docstring-in-stub
  |     ^^^^^^^^^
help: Remove docstring
  |
1 | class Qux:
  -     """qux"""  # snapshot: docstring-in-stub
2 +       # snapshot: docstring-in-stub
3 |
  |
note: This is an unsafe fix and may change runtime behavior
```
