# `unnecessary-key-check` (`RUF019`)

```toml
target-version = "py315"
lint.select = ["RUF019"]
```

## Boolean key checks

An explicit membership check followed by a lookup can use `dict.get`. The safe fix preserves an
enclosing negation.

```py
# snapshot: unnecessary-key-check
not ("key" in dct and dct["key"])
```

```snapshot
error[RUF019]: Unnecessary key check before dictionary access
 --> src/mdtest_snippet.py:2:6
  |
2 | not ("key" in dct and dct["key"])
  |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.get`
  |
1 | # snapshot: unnecessary-key-check
  - not ("key" in dct and dct["key"])
2 + not (dct.get("key"))
3 | # snapshot: unnecessary-key-check
  |
```

The same replacement applies inside an explicit `bool` conversion.

```py
# snapshot: unnecessary-key-check
bool("key" in dct and dct["key"])

```

```snapshot
error[RUF019]: Unnecessary key check before dictionary access
 --> src/mdtest_snippet.py:4:6
  |
4 | bool("key" in dct and dct["key"])
  |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.get`
  |
3 | # snapshot: unnecessary-key-check
  - bool("key" in dct and dct["key"])
4 + bool(dct.get("key"))
  |
```
