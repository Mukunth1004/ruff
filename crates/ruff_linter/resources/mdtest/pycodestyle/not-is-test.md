# `not-is-test` (`E714`)

```toml
target-version = "py315"
lint.select = ["E714"]
```

## Negated identity tests

Use `is not` instead of negating an `is` comparison. The safe fix applies to both ordinary names and
attribute expressions.

```py
# snapshot: not-is-test
if not X is Y:
    pass

```

```snapshot
error[E714]: Test for object identity should be `is not`
 --> src/mdtest_snippet.py:2:8
  |
2 | if not X is Y:
  |        ^^^^^^
help: Convert to `is not`
  |
1 | # snapshot: not-is-test
  - if not X is Y:
2 + if X is not Y:
3 |     pass
  |
```

```py
# snapshot: not-is-test
if not X.B is Y:
    pass

```

```snapshot
error[E714]: Test for object identity should be `is not`
 --> src/mdtest_snippet.py:6:8
  |
6 | if not X.B is Y:
  |        ^^^^^^^^
help: Convert to `is not`
  |
5 | # snapshot: not-is-test
  - if not X.B is Y:
6 + if X.B is not Y:
7 |     pass
  |
```
