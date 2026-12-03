# `pytest-warns-with-multiple-statements` (`PT031`)

```toml
target-version = "py315"
lint.select = ["PT031"]
```

## Simple and compound context-manager bodies

A `pytest.warns` block should isolate the statement that produces an expected warning. A single
simple statement, including a multiline call, is accepted; function and class definitions are also
accepted.

<!-- fmt:off -->

```py
import pytest


def test_ok():
    with pytest.warns(UserWarning):
        ...

```

<!-- fmt:on -->

A nested context manager whose body is simple is accepted, including an async context manager.

<!-- fmt:off -->

```py
async def test_ok_trivial_with():
    with pytest.warns(UserWarning):
        with context_manager_under_test():
            pass

    with pytest.warns(UserWarning):
        with context_manager_under_test():
            foo()

    with pytest.warns(UserWarning):
        async with context_manager_under_test():
            pass

```

```py
def test_ok_complex_single_call():
    with pytest.warns(UserWarning):
        foo(
            "",
            0,
        )


def test_ok_func_and_class():
    with pytest.warns(UserWarning):
        class Foo:
            pass

    with pytest.warns(UserWarning):
        def foo():
            pass

```

<!-- fmt:on -->

Multiple statements are reported as a range covering the entire context-manager statement.

<!-- fmt:off -->

```py
def test_error_multiple_statements():
    # snapshot: pytest-warns-with-multiple-statements
    with pytest.warns(UserWarning):
        foo()
        bar()

```

```snapshot
error[PT031]: `pytest.warns()` block should contain a single simple statement
  --> src/mdtest_snippet.py:40:5
   |
40 | /     with pytest.warns(UserWarning):
41 | |         foo()
42 | |         bar()
   | |_____________^
```

<!-- fmt:on -->

A compound body is reported as well: conditional and loop bodies are nontrivial, as is an async
context manager containing another conditional.

<!-- fmt:off -->

```py
async def test_error_complex_statement():
    # snapshot: pytest-warns-with-multiple-statements
    with pytest.warns(UserWarning):
        if True:
            foo()

    # error: [pytest-warns-with-multiple-statements] "`pytest.warns()` block should contain a single simple statement"
    with pytest.warns(UserWarning):
        for i in []:
            foo()

    # error: [pytest-warns-with-multiple-statements] "`pytest.warns()` block should contain a single simple statement"
    with pytest.warns(UserWarning):
        async for i in []:
            foo()

    # error: [pytest-warns-with-multiple-statements] "`pytest.warns()` block should contain a single simple statement"
    with pytest.warns(UserWarning):
        while True:
            foo()

    # snapshot: pytest-warns-with-multiple-statements
    with pytest.warns(UserWarning):
        async with context_manager_under_test():
            if True:
                foo()

```

```snapshot
error[PT031]: `pytest.warns()` block should contain a single simple statement
  --> src/mdtest_snippet.py:46:5
   |
46 | /     with pytest.warns(UserWarning):
47 | |         if True:
48 | |             foo()
   | |_________________^


error[PT031]: `pytest.warns()` block should contain a single simple statement
  --> src/mdtest_snippet.py:66:5
   |
66 | /     with pytest.warns(UserWarning):
67 | |         async with context_manager_under_test():
68 | |             if True:
69 | |                 foo()
   | |_____________________^
```

<!-- fmt:on -->

A `try` statement with an exception handler is another compound body.

<!-- fmt:off -->

```py
def test_error_try():
    # snapshot: pytest-warns-with-multiple-statements
    with pytest.warns(UserWarning):
        try:
            foo()
        except:
            raise

```

```snapshot
error[PT031]: `pytest.warns()` block should contain a single simple statement
  --> src/mdtest_snippet.py:73:5
   |
73 | /     with pytest.warns(UserWarning):
74 | |         try:
75 | |             foo()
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


    # error: [pytest-warns-with-multiple-statements] "`pytest.warns()` block should contain a single simple statement"
    with pytest.warns(RuntimeError):
        for a in b:
            print()

    # snapshot: pytest-warns-with-multiple-statements
    with pytest.warns(RuntimeError):
        for a in b:
            assert foo

    # error: [pytest-warns-with-multiple-statements] "`pytest.warns()` block should contain a single simple statement"
    with pytest.warns(RuntimeError):
        async for a in b:
            print()

    # error: [pytest-warns-with-multiple-statements] "`pytest.warns()` block should contain a single simple statement"
    with pytest.warns(RuntimeError):
        async for a in b:
            assert foo


```

```snapshot
error[PT031]: `pytest.warns()` block should contain a single simple statement
  --> src/mdtest_snippet.py:88:5
   |
88 | /     with pytest.warns(RuntimeError):
89 | |         for a in b:
90 | |             assert foo
   | |______________________^
```

```py
    with pytest.warns(RuntimeError):
        for a in b:
            pass

    with pytest.warns(RuntimeError):
        for a in b:
            ...

    with pytest.warns(RuntimeError):
        async for a in b:
            pass

    with pytest.warns(RuntimeError):
        async for a in b:
            ...

```

<!-- fmt:on -->
