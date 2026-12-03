# `pytest-useless-yield-fixture` (`PT022`)

```toml
target-version = "py315"
lint.select = ["PT022"]
```

## Yield without teardown

A fixture that only yields a resource without teardown can return it instead. Ruff offers an
unsafe fix; branching fixtures with cleanup are left unchanged.

<!-- fmt:off -->

```py
import pytest


@pytest.fixture()
def ok_complex_logic():
    if some_condition:
        resource = acquire_resource()
        yield resource
        resource.release()
        return
    yield None


@pytest.fixture()
def error():
    resource = acquire_resource()
    # snapshot: pytest-useless-yield-fixture
    yield resource

```

```snapshot
error[PT022]: No teardown in fixture `error`, use `return` instead of `yield`
  --> src/mdtest_snippet.py:18:5
   |
18 |     yield resource
   |     ^^^^^^^^^^^^^^
help: Replace `yield` with `return`
   |
17 |     # snapshot: pytest-useless-yield-fixture
   -     yield resource
18 +     return resource
19 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

When the fixture has a `Generator` return annotation, the fix also changes its return type to the
yielded type, for qualified and directly imported annotations.

<!-- fmt:off -->

```py
import typing
from typing import Generator


@pytest.fixture()
def ok_complex_logic() -> typing.Generator[Resource, None, None]:
    if some_condition:
        resource = acquire_resource()
        yield resource
        resource.release()
        return
    yield None


@pytest.fixture()
def error() -> typing.Generator[typing.Any, None, None]:
    resource = acquire_resource()
    # snapshot: pytest-useless-yield-fixture
    yield resource


@pytest.fixture()
def error() -> Generator[Resource, None, None]:
    resource = acquire_resource()
    # snapshot: pytest-useless-yield-fixture
    yield resource

```

```snapshot
error[PT022]: No teardown in fixture `error`, use `return` instead of `yield`
  --> src/mdtest_snippet.py:38:5
   |
38 |     yield resource
   |     ^^^^^^^^^^^^^^
help: Replace `yield` with `return`
   |
34 | @pytest.fixture()
   - def error() -> typing.Generator[typing.Any, None, None]:
35 + def error() -> typing.Any:
36 |     resource = acquire_resource()
37 |     # snapshot: pytest-useless-yield-fixture
   -     yield resource
38 +     return resource
39 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PT022]: No teardown in fixture `error`, use `return` instead of `yield`
  --> src/mdtest_snippet.py:45:5
   |
45 |     yield resource
   |     ^^^^^^^^^^^^^^
help: Replace `yield` with `return`
   |
41 | @pytest.fixture()
   - def error() -> Generator[Resource, None, None]:
42 + def error() -> Resource:
43 |     resource = acquire_resource()
44 |     # snapshot: pytest-useless-yield-fixture
   -     yield resource
45 +     return resource
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
