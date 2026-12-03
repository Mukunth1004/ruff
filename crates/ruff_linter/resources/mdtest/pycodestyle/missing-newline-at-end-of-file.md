# `missing-newline-at-end-of-file` (`W292`)

```toml
target-version = "py315"
lint.select = ["W292"]
```

## Missing final newline

A nonempty Python file without a final newline is reported. The safe fix adds the missing newline.

<!-- fmt:off -->

```py
def fn() -> None:
    # snapshot: missing-newline-at-end-of-file
    pass
```

```snapshot
error[W292]: No newline at end of file
 --> src/mdtest_snippet.py:3:9
  |
3 |     pass
  |         ^
help: Add trailing newline
  |
2 |     # snapshot: missing-newline-at-end-of-file
  -     pass
3 +     pass
  |
```

<!-- fmt:on -->

## Suppressed missing newline

A `noqa: W292` comment on the last line suppresses the diagnostic, even when that line has no final
newline.

<!-- fmt:off -->

```py
def fn() -> None:
    pass  # noqa: W292
```

<!-- fmt:on -->

## File with a final newline

A file that already ends with a newline is accepted.

<!-- fmt:off -->

```py
def fn() -> None:
    print("Newline present (no W292)")

```

<!-- fmt:on -->

## Empty file

An empty Python file is accepted.

```py
```
