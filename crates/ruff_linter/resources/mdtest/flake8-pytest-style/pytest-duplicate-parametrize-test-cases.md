# `pytest-duplicate-parametrize-test-cases` (`PT014`)

```toml
target-version = "py315"
lint.select = ["PT014"]
```

## Duplicate literal cases

Ruff reports repeated literal cases and offers an unsafe deletion that removes the duplicate.

<!-- fmt:off -->

```py
import pytest


# snapshot: pytest-duplicate-parametrize-test-cases
@pytest.mark.parametrize("x", [1, 1, 2])
def test_error_literal(x):
    ...

```

```snapshot
error[PT014]: Duplicate of test case at index 0 in `pytest.mark.parametrize`
 --> src/mdtest_snippet.py:5:35
  |
5 | @pytest.mark.parametrize("x", [1, 1, 2])
  |                                   ^
help: Remove duplicate test case
  |
4 | # snapshot: pytest-duplicate-parametrize-test-cases
  - @pytest.mark.parametrize("x", [1, 1, 2])
5 + @pytest.mark.parametrize("x", [1, 2])
6 | def test_error_literal(x):
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Distinct cases are not reported. Duplicate tuples in a multi-parameter case are reported as well.

<!-- fmt:off -->

```py
@pytest.mark.parametrize("x", [1, 2])
def test_ok(x):
    ...


# snapshot: pytest-duplicate-parametrize-test-cases
@pytest.mark.parametrize('data, spec', [(1.0, 1.0), (1.0, 1.0)])
def test_numbers(data, spec):
    ...

```

```snapshot
error[PT014]: Duplicate of test case at index 0 in `pytest.mark.parametrize`
  --> src/mdtest_snippet.py:15:53
   |
15 | @pytest.mark.parametrize('data, spec', [(1.0, 1.0), (1.0, 1.0)])
   |                                                     ^^^^^^^^^^
help: Remove duplicate test case
   |
14 | # snapshot: pytest-duplicate-parametrize-test-cases
   - @pytest.mark.parametrize('data, spec', [(1.0, 1.0), (1.0, 1.0)])
15 + @pytest.mark.parametrize('data, spec', [(1.0, 1.0)])
16 | def test_numbers(data, spec):
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
