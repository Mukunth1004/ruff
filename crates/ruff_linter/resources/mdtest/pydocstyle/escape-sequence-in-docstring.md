# `escape-sequence-in-docstring` (`D301`)

```toml
target-version = "py315"
lint.select = ["D301"]
lint.pydocstyle.ignore-decorators = ["functools.wraps"]
lint.pydocstyle.property-decorators = ["gi.repository.GObject.Property"]
```

## An escaped quote in a multiline docstring

<!-- fmt:off -->

Ruff offers an unsafe fix that adds a raw-string prefix to a docstring containing an escaped single quote.

```py
def should_add_raw_for_single_single_quote_escape():
    # snapshot: escape-sequence-in-docstring
    '''
    This is single quote escape \'.
    '''

```

```snapshot
error[D301]: Use `r"""` if any backslashes in a docstring
 --> src/mdtest_snippet.py:3:5
  |
3 | /     '''
4 | |     This is single quote escape \'.
5 | |     '''
  | |_______^
help: Add `r` prefix
  |
2 |     # snapshot: escape-sequence-in-docstring
  -     '''
3 +     r'''
4 |     This is single quote escape \'.
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
