# `raise-not-implemented` (`F901`)

```toml
target-version = "py315"
lint.select = ["F901"]
```

## Raising the sentinel

`NotImplemented` is a sentinel, not an exception. Ruff replaces it with `NotImplementedError`,
preserving whether the expression is called.

```py
def f() -> None:
    # snapshot: raise-not-implemented
    raise NotImplemented()


```

```snapshot
error[F901]: `raise NotImplemented` should be `raise NotImplementedError`
 --> src/mdtest_snippet.py:3:11
  |
3 |     raise NotImplemented()
  |           ^^^^^^^^^^^^^^
help: Use `raise NotImplementedError`
  |
2 |     # snapshot: raise-not-implemented
  -     raise NotImplemented()
3 +     raise NotImplementedError()
4 |
  |
```

```py
def g() -> None:
    # snapshot: raise-not-implemented
    raise NotImplemented


```

```snapshot
error[F901]: `raise NotImplemented` should be `raise NotImplementedError`
 --> src/mdtest_snippet.py:8:11
  |
8 |     raise NotImplemented
  |           ^^^^^^^^^^^^^^
help: Use `raise NotImplementedError`
  |
7 |     # snapshot: raise-not-implemented
  -     raise NotImplemented
8 +     raise NotImplementedError
9 |
  |
```

When `NotImplementedError` is shadowed, the fix imports `builtins` and qualifies the exception name.

```py
def h() -> None:
    NotImplementedError = "foo"
    # snapshot: raise-not-implemented
    raise NotImplemented

```

```snapshot
error[F901]: `raise NotImplemented` should be `raise NotImplementedError`
  --> src/mdtest_snippet.py:14:11
   |
14 |     raise NotImplemented
   |           ^^^^^^^^^^^^^^
help: Use `raise NotImplementedError`
   |
1  + import builtins
2  | def f() -> None:
--------------------------------------------------------------------------------
14 |     # snapshot: raise-not-implemented
   -     raise NotImplemented
15 +     raise builtins.NotImplementedError
   |
```
