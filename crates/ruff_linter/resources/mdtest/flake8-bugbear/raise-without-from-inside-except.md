# `raise-without-from-inside-except` (`B904`)

```toml
target-version = "py315"
lint.select = ["B904"]
```

## Raising a new exception

A new exception raised in an exception handler should state its cause with `from err` or suppress
the cause with `from None`. Bare reraises and reraising the bound exception are not reported;
raising a different name is.

<!-- fmt:off -->

```py
try:
    raise ValueError
except ValueError:
    if "abc":
        raise TypeError  # snapshot: raise-without-from-inside-except
    raise UserWarning  # error: [raise-without-from-inside-except] "Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling"
except AssertionError:
    raise  # Bare `raise` should not be an error
except Exception as err:
    assert err
    raise Exception("No cause here...")  # snapshot: raise-without-from-inside-except
except BaseException as err:
    raise err
except BaseException as err:
    raise some_other_err  # error: [raise-without-from-inside-except] "Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling"
finally:
    raise Exception("Nothing to chain from, so no warning here")

```

```snapshot
error[B904]: Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
 --> src/mdtest_snippet.py:5:9
  |
5 |         raise TypeError  # snapshot: raise-without-from-inside-except
  |         ^^^^^^^^^^^^^^^


error[B904]: Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
  --> src/mdtest_snippet.py:11:5
   |
11 |     raise Exception("No cause here...")  # snapshot: raise-without-from-inside-except
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

## Nested definitions

An exception raised by a function or method defined inside a handler is not raised by the handler
itself. A reraise in that nested function’s own handler is also valid.

<!-- fmt:off -->

```py
try:
    raise ValueError
except ValueError:
    # should not emit, since we are not raising something
    def proxy():
        raise NameError


try:
    from preferred_library import Thing
except ImportError:
    try:
        from fallback_library import Thing
    except ImportError:

        class Thing:
            def __getattr__(self, name):
                # same as the case above, should not emit.
                raise AttributeError


try:
    from preferred_library import Thing
except ImportError:
    try:
        from fallback_library import Thing
    except ImportError:

        def context_switch():
            try:
                raise ValueError
            except ValueError:
                raise

```

<!-- fmt:on -->

## Nested handler branches

New exceptions in conditional branches and match arms are still raised by the enclosing handler.

<!-- fmt:off -->

```py
try:
    ...
except Exception as e:
    if ...:
        raise RuntimeError("boom!")  # snapshot: raise-without-from-inside-except
    else:
        raise RuntimeError("bang!")  # error: [raise-without-from-inside-except] "Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling"


try:
    ...
except Exception as e:
    match 0:
        case 0:
            raise RuntimeError("boom!")  # snapshot: raise-without-from-inside-except

```

```snapshot
error[B904]: Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
 --> src/mdtest_snippet.py:5:9
  |
5 |         raise RuntimeError("boom!")  # snapshot: raise-without-from-inside-except
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B904]: Within an `except` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
  --> src/mdtest_snippet.py:15:13
   |
15 |             raise RuntimeError("boom!")  # snapshot: raise-without-from-inside-except
   |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

## Exception-group handlers

Exception-group handlers receive a corresponding `except*` message. New exceptions and different
names are reported, whereas bare reraises or the caught exception itself are not.

<!-- fmt:off -->

```py
try:
    ...
except* Exception as e:
    if ...:
        raise RuntimeError("boom!")  # snapshot: raise-without-from-inside-except
    else:
        raise RuntimeError("bang!")  # error: [raise-without-from-inside-except] "Within an `except*` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling"

try:
    raise ValueError
except* ValueError:
    if "abc":
        raise TypeError  # snapshot: raise-without-from-inside-except
    raise UserWarning  # error: [raise-without-from-inside-except] "Within an `except*` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling"
except* AssertionError:
    raise  # Bare `raise` should not be an error
except* Exception as err:
    assert err
    raise Exception("No cause here...")  # snapshot: raise-without-from-inside-except
except* BaseException as err:
    raise err
except* BaseException as err:
    raise some_other_err  # snapshot: raise-without-from-inside-except
finally:
    raise Exception("Nothing to chain from, so no warning here")

```

```snapshot
error[B904]: Within an `except*` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
 --> src/mdtest_snippet.py:5:9
  |
5 |         raise RuntimeError("boom!")  # snapshot: raise-without-from-inside-except
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B904]: Within an `except*` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
  --> src/mdtest_snippet.py:13:9
   |
13 |         raise TypeError  # snapshot: raise-without-from-inside-except
   |         ^^^^^^^^^^^^^^^


error[B904]: Within an `except*` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
  --> src/mdtest_snippet.py:19:5
   |
19 |     raise Exception("No cause here...")  # snapshot: raise-without-from-inside-except
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B904]: Within an `except*` clause, raise exceptions with `raise ... from err` or `raise ... from None` to distinguish them from errors in exception handling
  --> src/mdtest_snippet.py:23:5
   |
23 |     raise some_other_err  # snapshot: raise-without-from-inside-except
   |     ^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->
