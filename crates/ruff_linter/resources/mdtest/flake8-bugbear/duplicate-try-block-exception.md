# `duplicate-try-block-exception` (`B025`)

```toml
target-version = "py315"
lint.select = ["B025"]
```

## Repeated handlers

A later handler for an exception already caught by the same `try` is unreachable for that
exception. A single handler and a `finally` clause do not repeat it.

<!-- fmt:off -->

```py
import pickle

try:
    a = 1
except ValueError:
    a = 2
finally:
    a = 3

try:
    a = 1
except ValueError:
    a = 2
except ValueError:  # snapshot: duplicate-try-block-exception
    a = 2

```

```snapshot
error[B025]: try-except block with duplicate exception `ValueError`
  --> src/mdtest_snippet.py:14:8
   |
14 | except ValueError:  # snapshot: duplicate-try-block-exception
   |        ^^^^^^^^^^
```

<!-- fmt:on -->

Qualified exception names are recognized across intervening handlers, and tuple members are
checked individually.

<!-- fmt:off -->

```py
try:
    a = 1
except pickle.PickleError:
    a = 2
except ValueError:
    a = 2
except pickle.PickleError:  # snapshot: duplicate-try-block-exception
    a = 2

try:
    a = 1
except (ValueError, TypeError):
    a = 2
except ValueError:  # snapshot: duplicate-try-block-exception
    a = 2
except (OSError, TypeError):  # snapshot: duplicate-try-block-exception
    a = 2

```

```snapshot
error[B025]: try-except block with duplicate exception `pickle.PickleError`
  --> src/mdtest_snippet.py:23:8
   |
23 | except pickle.PickleError:  # snapshot: duplicate-try-block-exception
   |        ^^^^^^^^^^^^^^^^^^


error[B025]: try-except block with duplicate exception `ValueError`
  --> src/mdtest_snippet.py:30:8
   |
30 | except ValueError:  # snapshot: duplicate-try-block-exception
   |        ^^^^^^^^^^


error[B025]: try-except block with duplicate exception `TypeError`
  --> src/mdtest_snippet.py:32:18
   |
32 | except (OSError, TypeError):  # snapshot: duplicate-try-block-exception
   |                  ^^^^^^^^^
```

<!-- fmt:on -->

Exception-group handlers use the same check and report a distinct `try-except*` message.

<!-- fmt:off -->

```py
try:
    a = 1
except* ValueError:
    a = 2
except* ValueError:  # snapshot: duplicate-try-block-exception
    a = 2

try:
    a = 1
except* pickle.PickleError:
    a = 2
except* ValueError:
    a = 2
except* pickle.PickleError:  # snapshot: duplicate-try-block-exception
    a = 2

try:
    a = 1
except* (ValueError, TypeError):
    a = 2
except* ValueError:  # snapshot: duplicate-try-block-exception
    a = 2
except* (OSError, TypeError):  # snapshot: duplicate-try-block-exception
    a = 2

```

```snapshot
error[B025]: try-except* block with duplicate exception `ValueError`
  --> src/mdtest_snippet.py:39:9
   |
39 | except* ValueError:  # snapshot: duplicate-try-block-exception
   |         ^^^^^^^^^^


error[B025]: try-except* block with duplicate exception `pickle.PickleError`
  --> src/mdtest_snippet.py:48:9
   |
48 | except* pickle.PickleError:  # snapshot: duplicate-try-block-exception
   |         ^^^^^^^^^^^^^^^^^^


error[B025]: try-except* block with duplicate exception `ValueError`
  --> src/mdtest_snippet.py:55:9
   |
55 | except* ValueError:  # snapshot: duplicate-try-block-exception
   |         ^^^^^^^^^^


error[B025]: try-except* block with duplicate exception `TypeError`
  --> src/mdtest_snippet.py:57:19
   |
57 | except* (OSError, TypeError):  # snapshot: duplicate-try-block-exception
   |                   ^^^^^^^^^
```

<!-- fmt:on -->
