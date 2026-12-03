# Indented form feed

```toml
target-version = "py315"
lint.select = ["RUF054"]
lint.preview = true
```

## Space-indented form feeds

A form feed following indentation is reported. The examples contain literal form feed characters,
which the diagnostics display as `␌`.

<!-- fmt:off -->

```py
# snapshot: indented-form-feed
 
```

```snapshot
error[RUF054]: Indented form feed
 --> src/mdtest_snippet.py:2:2
  |
2 |  ␌
  |  ^
help: Remove form feed
```

The same check applies when a form feed precedes a statement in an indented suite.

```py

if False:
    print('F')
    # snapshot: indented-form-feed
    print('T')
```

```snapshot
error[RUF054]: Indented form feed
 --> src/mdtest_snippet.py:7:5
  |
7 |     ␌print('T')
  |     ^
help: Remove form feed
```

A form feed at the beginning of a line, including consecutive form feeds, is accepted. A form feed
after a function header is outside the leading indentation.

```py





def _():
    pass

```

<!-- fmt:on -->
