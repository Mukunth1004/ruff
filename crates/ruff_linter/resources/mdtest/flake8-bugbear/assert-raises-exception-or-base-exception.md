# `assert-raises-exception-or-base-exception` (`B017`)

```toml
target-version = "py315"
lint.select = ["B017"]
```

## Context-manager assertions

Catching `Exception` or `BaseException` in an exception assertion can hide unrelated failures.
Ruff reports broad unittest and pytest assertions, including keyword forms and assertions among
multiple context managers.

<!-- fmt:off -->

```py
import asyncio
import unittest
import pytest, contextlib

CONSTANT = True


def something_else() -> None:
    for i in (1, 2, 3):
        print(i)


class Foo:
    pass


class Foobar(unittest.TestCase):
    def evil_raises(self) -> None:
        # snapshot: assert-raises-exception-or-base-exception
        with self.assertRaises(Exception):
            raise Exception("Evil I say!")

    def also_evil_raises(self) -> None:
        # snapshot: assert-raises-exception-or-base-exception
        with self.assertRaises(BaseException):
            raise Exception("Evil I say!")

```

```snapshot
error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:20:14
   |
20 |         with self.assertRaises(Exception):
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B017]: Do not assert blind exception: `BaseException`
  --> src/mdtest_snippet.py:25:14
   |
25 |         with self.assertRaises(BaseException):
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

Captured exceptions, regular-expression assertions and specific exceptions are not reported.

<!-- fmt:off -->

```py
    def context_manager_raises(self) -> None:
        with self.assertRaises(Exception) as ex:
            raise Exception("Context manager is good")
        self.assertEqual("Context manager is good", str(ex.exception))

    def regex_raises(self) -> None:
        with self.assertRaisesRegex(Exception, "Regex is good"):
            raise Exception("Regex is good")

    def raises_with_absolute_reference(self):
        with self.assertRaises(asyncio.CancelledError):
            Foo()

```

<!-- fmt:on -->

Pytest context managers are checked independently; a positional message or explicit `match`
narrows the assertion.

<!-- fmt:off -->

```py
def test_pytest_raises():
    # snapshot: assert-raises-exception-or-base-exception
    with pytest.raises(Exception):
        raise ValueError("Hello")

    # snapshot: assert-raises-exception-or-base-exception
    with pytest.raises(Exception), pytest.raises(ValueError):
        raise ValueError("Hello")

    with pytest.raises(Exception, "hello"):
        raise ValueError("This is fine")

    with pytest.raises(Exception, match="hello"):
        raise ValueError("This is also fine")

    # snapshot: assert-raises-exception-or-base-exception
    with contextlib.nullcontext(), pytest.raises(Exception):
        raise ValueError("Multiple context managers")

```

```snapshot
error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:43:10
   |
43 |     with pytest.raises(Exception):
   |          ^^^^^^^^^^^^^^^^^^^^^^^^


error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:47:10
   |
47 |     with pytest.raises(Exception), pytest.raises(ValueError):
   |          ^^^^^^^^^^^^^^^^^^^^^^^^


error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:57:36
   |
57 |     with contextlib.nullcontext(), pytest.raises(Exception):
   |                                    ^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

The expected exception can also be passed by keyword to pytest or unittest.

<!-- fmt:off -->

```py
def test_pytest_raises_keyword():
    # snapshot: assert-raises-exception-or-base-exception
    with pytest.raises(expected_exception=Exception):
        raise ValueError("Should be flagged")

def test_assert_raises_keyword():
    class TestKwargs(unittest.TestCase):
        def test_method(self):
            # snapshot: assert-raises-exception-or-base-exception
            with self.assertRaises(exception=Exception):
                raise ValueError("Should be flagged")

            # snapshot: assert-raises-exception-or-base-exception
            with self.assertRaises(exception=BaseException):
                raise ValueError("Should be flagged")

```

```snapshot
error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:62:10
   |
62 |     with pytest.raises(expected_exception=Exception):
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:69:18
   |
69 |             with self.assertRaises(exception=Exception):
   |                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B017]: Do not assert blind exception: `BaseException`
  --> src/mdtest_snippet.py:73:18
   |
73 |             with self.assertRaises(exception=BaseException):
   |                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

## Callable assertions

Both libraries also accept a callable to execute. Broad exception classes are reported in this
form too, unless pytest receives a `match` expression.

<!-- fmt:off -->

```py
import unittest
import pytest


def something_else() -> None:
    for i in (1, 2, 3):
        print(i)


class Foo:
    pass


class Foobar(unittest.TestCase):
    def call_form_raises(self) -> None:
        # snapshot: assert-raises-exception-or-base-exception
        self.assertRaises(Exception, something_else)
        # snapshot: assert-raises-exception-or-base-exception
        self.assertRaises(BaseException, something_else)

```

```snapshot
error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:17:9
   |
17 |         self.assertRaises(Exception, something_else)
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B017]: Do not assert blind exception: `BaseException`
  --> src/mdtest_snippet.py:19:9
   |
19 |         self.assertRaises(BaseException, something_else)
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

```py
def test_pytest_call_form() -> None:
    # snapshot: assert-raises-exception-or-base-exception
    pytest.raises(Exception, something_else)
    # snapshot: assert-raises-exception-or-base-exception
    pytest.raises(BaseException, something_else)

    pytest.raises(Exception, something_else, match="hello")

```

```snapshot
error[B017]: Do not assert blind exception: `Exception`
  --> src/mdtest_snippet.py:23:5
   |
23 |     pytest.raises(Exception, something_else)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[B017]: Do not assert blind exception: `BaseException`
  --> src/mdtest_snippet.py:25:5
   |
25 |     pytest.raises(BaseException, something_else)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->
