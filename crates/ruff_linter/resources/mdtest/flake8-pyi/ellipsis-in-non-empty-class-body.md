# `ellipsis-in-non-empty-class-body` (`PYI013`)

```toml
target-version = "py315"
lint.select = ["PYI013"]
```

## Ellipsis before an attribute

A class body with an annotated attribute does not need an ellipsis as a placeholder. Ruff safely
removes the ellipsis.

```pyi
class MyClass:
    # snapshot: ellipsis-in-non-empty-class-body
    ...
    value: int

```

```snapshot
error[PYI013]: Non-empty class body must not contain `...`
 --> src/mdtest_snippet.pyi:3:5
  |
3 |     ...
  |     ^^^
help: Remove unnecessary `...`
  |
2 |     # snapshot: ellipsis-in-non-empty-class-body
  -     ...
3 |     value: int
  |
```
