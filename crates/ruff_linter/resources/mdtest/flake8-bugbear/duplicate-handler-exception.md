# `duplicate-handler-exception` (`B014`)

```toml
target-version = "py315"
lint.select = ["B014"]
```

## Duplicate exceptions in one handler

An exception listed more than once in a handler tuple is redundant. Different exception types,
including subclass relationships, are not reported by this rule.

<!-- fmt:off -->

```py
import binascii
import re

try:
    pass
except (Exception, TypeError):
    # TypeError is a subclass of Exception, so it doesn't add anything
    pass

try:
    pass
# snapshot: duplicate-handler-exception
except (OSError, OSError) as err:
    # Duplicate exception types are useless
    pass

```

```snapshot
error[B014]: Exception handler with duplicate exception: `OSError`
  --> src/mdtest_snippet.py:13:8
   |
13 | except (OSError, OSError) as err:
   |        ^^^^^^^^^^^^^^^^^^
help: De-duplicate exceptions
   |
12 | # snapshot: duplicate-handler-exception
   - except (OSError, OSError) as err:
13 + except OSError as err:
14 |     # Duplicate exception types are useless
   |
```

<!-- fmt:on -->

User-defined classes are compared by name. Listing a subclass alongside `Exception` or
`BaseException` does not repeat the same exception expression.

<!-- fmt:off -->

```py
class MyError(Exception):
    pass


try:
    pass
# snapshot: duplicate-handler-exception
except (MyError, MyError):
    # Detect duplicate non-builtin errors
    pass


try:
    pass
except (MyError, Exception) as e:
    pass


try:
    pass
except (MyError, BaseException) as e:
    pass

```

```snapshot
error[B014]: Exception handler with duplicate exception: `MyError`
  --> src/mdtest_snippet.py:24:8
   |
24 | except (MyError, MyError):
   |        ^^^^^^^^^^^^^^^^^^
help: De-duplicate exceptions
   |
23 | # snapshot: duplicate-handler-exception
   - except (MyError, MyError):
24 + except MyError:
25 |     # Detect duplicate non-builtin errors
   |
```

<!-- fmt:on -->

Qualified exception names are compared exactly. Distinct names are not treated as textual
duplicates, even when Python aliases them to the same exception class.

<!-- fmt:off -->

```py
try:
    pass
# snapshot: duplicate-handler-exception
except (re.error, re.error):
    # Duplicate exception types as attributes
    pass


try:
    pass
except (IOError, EnvironmentError, OSError):
    pass


try:
    pass
except (MyException, NotImplemented):
    # NotImplemented is not an exception, let's not crash on it.
    pass


try:
    pass
except (ValueError, binascii.Error):
    # binascii.Error is a subclass of ValueError.
    pass

```

```snapshot
error[B014]: Exception handler with duplicate exception: `re.error`
  --> src/mdtest_snippet.py:43:8
   |
43 | except (re.error, re.error):
   |        ^^^^^^^^^^^^^^^^^^^^
help: De-duplicate exceptions
   |
42 | # snapshot: duplicate-handler-exception
   - except (re.error, re.error):
43 + except re.error:
44 |     # Duplicate exception types as attributes
   |
```

<!-- fmt:on -->

The fix retains other exception types and supplies whitespace if the tuple immediately follows
`except`. These cases cover [the duplicate-removal](https://github.com/astral-sh/ruff/issues/6412)
and [spacing](https://github.com/astral-sh/ruff/issues/7455#issuecomment-1739801758) regressions.

<!-- fmt:off -->

```py
try:
    pass
# snapshot: duplicate-handler-exception
except (ValueError, ValueError, TypeError):
    pass

```

```snapshot
error[B014]: Exception handler with duplicate exception: `ValueError`
  --> src/mdtest_snippet.py:70:8
   |
70 | except (ValueError, ValueError, TypeError):
   |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: De-duplicate exceptions
   |
69 | # snapshot: duplicate-handler-exception
   - except (ValueError, ValueError, TypeError):
70 + except (ValueError, TypeError):
71 |     pass
   |
```

```py
try:
    pas
# snapshot: duplicate-handler-exception
except(re.error, re.error):
    p

```

```snapshot
error[B014]: Exception handler with duplicate exception: `re.error`
  --> src/mdtest_snippet.py:76:7
   |
76 | except(re.error, re.error):
   |       ^^^^^^^^^^^^^^^^^^^^
help: De-duplicate exceptions
   |
75 | # snapshot: duplicate-handler-exception
   - except(re.error, re.error):
76 + except re.error:
77 |     p
   |
```

<!-- fmt:on -->

A multiline rewrite that removes an intervening comment is unsafe.

<!-- fmt:off -->

```py
try:
    pass
# snapshot: duplicate-handler-exception
except (
    ValueError,
    ValueError,
    # text
    TypeError,
):
    pass

```

```snapshot
error[B014]: Exception handler with duplicate exception: `ValueError`
  --> src/mdtest_snippet.py:82:8
   |
82 |   except (
   |  ________^
83 | |     ValueError,
84 | |     ValueError,
85 | |     # text
86 | |     TypeError,
87 | | ):
   | |_^
help: De-duplicate exceptions
   |
81 | # snapshot: duplicate-handler-exception
   - except (
   -     ValueError,
   -     ValueError,
   -     # text
   -     TypeError,
   - ):
82 + except (ValueError, TypeError):
83 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
