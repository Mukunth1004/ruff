# `pytest-unnecessary-asyncio-mark-on-fixture` (`PT024`)

```toml
target-version = "py315"
lint.select = ["PT024"]
```

## asyncio marks on fixtures

An asyncio mark is valid on an async test but unnecessary on an async fixture. Ruff safely removes
it whether the mark is bare or called and whether it appears before or after the fixture
decorator.

<!-- fmt:off -->

```py
import pytest


@pytest.mark.asyncio()
async def test_something():  # Ok not fixture
    pass


@pytest.mark.asyncio
async def test_something():  # Ok not fixture no parens
    pass

```

```py
# snapshot: pytest-unnecessary-asyncio-mark-on-fixture
@pytest.mark.asyncio()
@pytest.fixture()
async def my_fixture():  # Error before
    return 0


# snapshot: pytest-unnecessary-asyncio-mark-on-fixture
@pytest.mark.asyncio
@pytest.fixture()
async def my_fixture():  # Error before no parens
    return 0


@pytest.fixture()
# snapshot: pytest-unnecessary-asyncio-mark-on-fixture
@pytest.mark.asyncio()
async def my_fixture():  # Error after
    return 0


@pytest.fixture()
# snapshot: pytest-unnecessary-asyncio-mark-on-fixture
@pytest.mark.asyncio
async def my_fixture():  # Error after no parens
    return 0

```

```snapshot
error[PT024]: `pytest.mark.asyncio` is unnecessary for fixtures
  --> src/mdtest_snippet.py:14:1
   |
14 | @pytest.mark.asyncio()
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Remove `pytest.mark.asyncio`
   |
13 | # snapshot: pytest-unnecessary-asyncio-mark-on-fixture
   - @pytest.mark.asyncio()
14 | @pytest.fixture()
   |


error[PT024]: `pytest.mark.asyncio` is unnecessary for fixtures
  --> src/mdtest_snippet.py:21:1
   |
21 | @pytest.mark.asyncio
   | ^^^^^^^^^^^^^^^^^^^^
help: Remove `pytest.mark.asyncio`
   |
20 | # snapshot: pytest-unnecessary-asyncio-mark-on-fixture
   - @pytest.mark.asyncio
21 | @pytest.fixture()
   |


error[PT024]: `pytest.mark.asyncio` is unnecessary for fixtures
  --> src/mdtest_snippet.py:29:1
   |
29 | @pytest.mark.asyncio()
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Remove `pytest.mark.asyncio`
   |
28 | # snapshot: pytest-unnecessary-asyncio-mark-on-fixture
   - @pytest.mark.asyncio()
29 | async def my_fixture():  # Error after
   |


error[PT024]: `pytest.mark.asyncio` is unnecessary for fixtures
  --> src/mdtest_snippet.py:36:1
   |
36 | @pytest.mark.asyncio
   | ^^^^^^^^^^^^^^^^^^^^
help: Remove `pytest.mark.asyncio`
   |
35 | # snapshot: pytest-unnecessary-asyncio-mark-on-fixture
   - @pytest.mark.asyncio
36 | async def my_fixture():  # Error after no parens
   |
```

<!-- fmt:on -->
