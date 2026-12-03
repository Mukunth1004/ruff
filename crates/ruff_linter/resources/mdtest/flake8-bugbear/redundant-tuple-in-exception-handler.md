# `redundant-tuple-in-exception-handler` (`B013`)

```toml
target-version = "py315"
lint.select = ["B013"]
```

## Singleton exception tuples

A one-item exception tuple can be replaced by the exception itself. Multiple exceptions and
starred exception collections are left unchanged. The fix also supplies spacing when `except`
immediately precedes the tuple.

<!-- fmt:off -->

```py
retriable_exceptions = (FileExistsError, FileNotFoundError)

try:
    pass
# snapshot: redundant-tuple-in-exception-handler
except (ValueError,):
    pass
except AttributeError:
    pass
except (ImportError, TypeError):
    pass
except (*retriable_exceptions,):
    pass
# snapshot: redundant-tuple-in-exception-handler
except(ValueError,):
    pass

```

```snapshot
error[B013]: A length-one tuple literal is redundant in exception handlers
 --> src/mdtest_snippet.py:6:8
  |
6 | except (ValueError,):
  |        ^^^^^^^^^^^^^
help: Replace with `except ValueError`
  |
5 | # snapshot: redundant-tuple-in-exception-handler
  - except (ValueError,):
6 + except ValueError:
7 |     pass
  |


error[B013]: A length-one tuple literal is redundant in exception handlers
  --> src/mdtest_snippet.py:15:7
   |
15 | except(ValueError,):
   |       ^^^^^^^^^^^^^
help: Replace with `except ValueError`
   |
14 | # snapshot: redundant-tuple-in-exception-handler
   - except(ValueError,):
15 + except ValueError:
16 |     pass
   |
```

```py
list_exceptions = [FileExistsError, FileNotFoundError]

try:
    pass
except (*list_exceptions,):
    pass

```

<!-- fmt:on -->

Removing a comment from a multiline tuple makes the fix unsafe.

<!-- fmt:off -->

```py
try:
    ...
# snapshot: redundant-tuple-in-exception-handler
except (
        ValueError,
        # text
        ):
    ...
```

```snapshot
error[B013]: A length-one tuple literal is redundant in exception handlers
  --> src/mdtest_snippet.py:28:8
   |
28 |   except (
   |  ________^
29 | |         ValueError,
30 | |         # text
31 | |         ):
   | |_________^
help: Replace with `except ValueError`
   |
27 | # snapshot: redundant-tuple-in-exception-handler
   - except (
   -         ValueError,
   -         # text
   -         ):
28 + except ValueError:
29 |     ...
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
