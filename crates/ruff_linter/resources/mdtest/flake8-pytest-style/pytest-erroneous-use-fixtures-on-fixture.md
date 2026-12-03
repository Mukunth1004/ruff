# `pytest-erroneous-use-fixtures-on-fixture` (`PT025`)

```toml
target-version = "py315"
lint.select = ["PT025"]
```

## usefixtures on fixtures

`pytest.mark.usefixtures` applies to tests, not fixtures. Ruff safely removes the ineffective mark
from a fixture whether it appears before or after the fixture decorator.

<!-- fmt:off -->

```py
import pytest


@pytest.mark.usefixtures("a")
def test_something():  # Ok not fixture
    pass

```

```py
# snapshot: pytest-erroneous-use-fixtures-on-fixture
@pytest.mark.usefixtures("a")
@pytest.fixture()
def my_fixture():  # Error before
    return 0


@pytest.fixture()
# snapshot: pytest-erroneous-use-fixtures-on-fixture
@pytest.mark.usefixtures("a")
def my_fixture():  # Error after
    return 0

```

```snapshot
error[PT025]: `pytest.mark.usefixtures` has no effect on fixtures
 --> src/mdtest_snippet.py:9:1
  |
9 | @pytest.mark.usefixtures("a")
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `pytest.mark.usefixtures`
  |
8 | # snapshot: pytest-erroneous-use-fixtures-on-fixture
  - @pytest.mark.usefixtures("a")
9 | @pytest.fixture()
  |


error[PT025]: `pytest.mark.usefixtures` has no effect on fixtures
  --> src/mdtest_snippet.py:17:1
   |
17 | @pytest.mark.usefixtures("a")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `pytest.mark.usefixtures`
   |
16 | # snapshot: pytest-erroneous-use-fixtures-on-fixture
   - @pytest.mark.usefixtures("a")
17 | def my_fixture():  # Error after
   |
```

<!-- fmt:on -->
