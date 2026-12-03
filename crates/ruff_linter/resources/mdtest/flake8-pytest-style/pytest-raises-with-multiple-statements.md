# `pytest-raises-with-multiple-statements` (`PT012`)

```toml
target-version = "py315"
lint.select = ["PT012"]
```

## Simple and compound context-manager bodies

A `pytest.raises` block should isolate the statement that produces an expected exception. A single
simple statement, including a multiline call, is accepted; function and class definitions are also
accepted.

<!-- fmt:off -->

```py
import pytest


def test_ok():
    with pytest.raises(AttributeError):
        [].size

```

<!-- fmt:on -->

A nested context manager whose body is simple is accepted, including an async context manager.

<!-- fmt:off -->

```py
async def test_ok_trivial_with():
    with pytest.raises(AttributeError):
        with context_manager_under_test():
            pass

    with pytest.raises(ValueError):
        with context_manager_under_test():
            raise ValueError

    with pytest.raises(AttributeError):
        async with context_manager_under_test():
            pass

```

```py
def test_ok_complex_single_call():
    with pytest.raises(AttributeError):
        my_func(
            [].size,
            [].size,
        )


def test_ok_func_and_class():
    with pytest.raises(AttributeError):
        class A:
            pass

    with pytest.raises(AttributeError):
        def f():
            pass

```

<!-- fmt:on -->

Multiple statements are reported as a range covering the entire context-manager statement.

<!-- fmt:off -->

```py
def test_error_multiple_statements():
    # snapshot: pytest-raises-with-multiple-statements
    with pytest.raises(AttributeError):
        len([])
        [].size

```

```snapshot
error[PT012]: `pytest.raises()` block should contain a single simple statement
  --> src/mdtest_snippet.py:40:5
   |
40 | /     with pytest.raises(AttributeError):
41 | |         len([])
42 | |         [].size
   | |_______________^
```

<!-- fmt:on -->

A compound body is reported as well: conditional and loop bodies are nontrivial, as is an async
context manager containing another conditional.

<!-- fmt:off -->

```py
async def test_error_complex_statement():
    # snapshot: pytest-raises-with-multiple-statements
    with pytest.raises(AttributeError):
        if True:
            [].size

    # error: [pytest-raises-with-multiple-statements] "`pytest.raises()` block should contain a single simple statement"
    with pytest.raises(AttributeError):
        for i in []:
            [].size

    # error: [pytest-raises-with-multiple-statements] "`pytest.raises()` block should contain a single simple statement"
    with pytest.raises(AttributeError):
        async for i in []:
            [].size

    # error: [pytest-raises-with-multiple-statements] "`pytest.raises()` block should contain a single simple statement"
    with pytest.raises(AttributeError):
        while True:
            [].size

    # snapshot: pytest-raises-with-multiple-statements
    with pytest.raises(AttributeError):
        async with context_manager_under_test():
            if True:
                raise Exception

```

```snapshot
error[PT012]: `pytest.raises()` block should contain a single simple statement
  --> src/mdtest_snippet.py:46:5
   |
46 | /     with pytest.raises(AttributeError):
47 | |         if True:
48 | |             [].size
   | |___________________^


error[PT012]: `pytest.raises()` block should contain a single simple statement
  --> src/mdtest_snippet.py:66:5
   |
66 | /     with pytest.raises(AttributeError):
67 | |         async with context_manager_under_test():
68 | |             if True:
69 | |                 raise Exception
   | |_______________________________^
```

<!-- fmt:on -->

A `try` statement with an exception handler is another compound body.

<!-- fmt:off -->

```py
def test_error_try():
    # snapshot: pytest-raises-with-multiple-statements
    with pytest.raises(AttributeError):
        try:
            [].size
        except:
            raise

```

```snapshot
error[PT012]: `pytest.raises()` block should contain a single simple statement
  --> src/mdtest_snippet.py:73:5
   |
73 | /     with pytest.raises(AttributeError):
74 | |         try:
75 | |             [].size
76 | |         except:
77 | |             raise
   | |_________________^
```

<!-- fmt:on -->

A loop that executes a call or assertion is reported; a loop containing only `pass` or an ellipsis
is not ([regression](https://github.com/astral-sh/ruff/issues/9730)).

<!-- fmt:off -->

```py
def test_for_loops():


    # error: [pytest-raises-with-multiple-statements] "`pytest.raises()` block should contain a single simple statement"
    with pytest.raises(RuntimeError):
        for a in b:
            print()

    # snapshot: pytest-raises-with-multiple-statements
    with pytest.raises(RuntimeError):
        for a in b:
            assert foo

    # error: [pytest-raises-with-multiple-statements] "`pytest.raises()` block should contain a single simple statement"
    with pytest.raises(RuntimeError):
        async for a in b:
            print()

    # error: [pytest-raises-with-multiple-statements] "`pytest.raises()` block should contain a single simple statement"
    with pytest.raises(RuntimeError):
        async for a in b:
            assert foo


```

```snapshot
error[PT012]: `pytest.raises()` block should contain a single simple statement
  --> src/mdtest_snippet.py:88:5
   |
88 | /     with pytest.raises(RuntimeError):
89 | |         for a in b:
90 | |             assert foo
   | |______________________^
```

```py
    with pytest.raises(RuntimeError):
        for a in b:
            pass

    with pytest.raises(RuntimeError):
        for a in b:
            ...

    with pytest.raises(RuntimeError):
        async for a in b:
            pass

    with pytest.raises(RuntimeError):
        async for a in b:
            ...

```

<!-- fmt:on -->
