# `datetime-timezone-utc` (`UP017`)

```toml
target-version = "py311"
lint.select = ["UP017"]
```

## UTC timezone aliases

Python 3.11 provides `datetime.UTC` as an alias for `datetime.timezone.utc`. Other timezone
constructions are unaffected.

<!-- fmt:off -->

```py
def func():
    import datetime

    print(datetime.timezone(-1))


```

The fix updates a directly imported `timezone` and imports `UTC`.

```py
def func():
    from datetime import timezone

    # snapshot: datetime-timezone-utc
    print(timezone.utc)


```

```snapshot
error[UP017]: Use `datetime.UTC` alias
  --> src/mdtest_snippet.py:11:11
   |
11 |     print(timezone.utc)
   |           ^^^^^^^^^^^^
help: Convert to `datetime.UTC` alias
   |
1  + from datetime import UTC
2  | def func():
--------------------------------------------------------------------------------
11 |     # snapshot: datetime-timezone-utc
   -     print(timezone.utc)
12 +     print(UTC)
13 |
   |
```

An alias for the imported `timezone` is resolved too.

```py
def func():
    from datetime import timezone as tz

    # snapshot: datetime-timezone-utc
    print(tz.utc)


```

```snapshot
error[UP017]: Use `datetime.UTC` alias
  --> src/mdtest_snippet.py:18:11
   |
18 |     print(tz.utc)
   |           ^^^^^^
help: Convert to `datetime.UTC` alias
   |
1  + from datetime import UTC
2  | def func():
--------------------------------------------------------------------------------
18 |     # snapshot: datetime-timezone-utc
   -     print(tz.utc)
19 +     print(UTC)
20 |
   |
```

A module-qualified access becomes `datetime.UTC`.

```py
def func():
    import datetime

    # snapshot: datetime-timezone-utc
    print(datetime.timezone.utc)


```

```snapshot
error[UP017]: Use `datetime.UTC` alias
  --> src/mdtest_snippet.py:25:11
   |
25 |     print(datetime.timezone.utc)
   |           ^^^^^^^^^^^^^^^^^^^^^
help: Convert to `datetime.UTC` alias
   |
24 |     # snapshot: datetime-timezone-utc
   -     print(datetime.timezone.utc)
25 +     print(datetime.UTC)
26 |
   |
```

The module alias remains in the replacement.

```py
def func():
    import datetime as dt

    # snapshot: datetime-timezone-utc
    print(dt.timezone.utc)


```

```snapshot
error[UP017]: Use `datetime.UTC` alias
  --> src/mdtest_snippet.py:32:11
   |
32 |     print(dt.timezone.utc)
   |           ^^^^^^^^^^^^^^^
help: Convert to `datetime.UTC` alias
   |
31 |     # snapshot: datetime-timezone-utc
   -     print(dt.timezone.utc)
32 +     print(dt.UTC)
33 |
   |
```

An access containing a comment has an unsafe fix because the rewrite removes that comment.

```py
def func():
    import datetime

    print((
        # snapshot: datetime-timezone-utc
        datetime
        .timezone  # text
        .utc
    ))


```

```snapshot
error[UP017]: Use `datetime.UTC` alias
  --> src/mdtest_snippet.py:40:9
   |
40 | /         datetime
41 | |         .timezone  # text
42 | |         .utc
   | |____________^
help: Convert to `datetime.UTC` alias
   |
39 |         # snapshot: datetime-timezone-utc
   -         datetime
   -         .timezone  # text
   -         .utc
40 +         datetime.UTC
41 |     ))
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
