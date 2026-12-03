# `pytest-fixture-finalizer-callback` (`PT021`)

```toml
target-version = "py315"
lint.select = ["PT021"]
```

## Fixture teardown callbacks

Registering a teardown callback on the fixture’s `request` parameter is reported; use a yield fixture
instead. A different request object, a helper function, and callbacks registered inside a
nested function are not mistaken for the fixture callback.

<!-- fmt:off -->

```py
import functools

import pytest


@pytest.fixture()
def my_fixture():  # OK return
    return 0


@pytest.fixture()
def my_fixture():  # OK yield
    resource = acquire_resource()
    yield resource
    resource.release()


@pytest.fixture()
def my_fixture():  # OK other request
    request = get_request()
    request.addfinalizer(finalizer)
    return request


def create_resource(arg, request):  # OK other function
    resource = Resource(arg)
    request.addfinalizer(resource.release)
    return resource


@pytest.fixture()
def resource_factory(request):
    return functools.partial(create_resource, request=request)


@pytest.fixture()
def resource_factory(request):  # OK other function
    def create_resource(arg) -> Resource:
        resource = Resource(arg)
        request.addfinalizer(resource.release)
        return resource

    return create_resource

```

<!-- fmt:on -->

The callback is reported whether the fixture returns or yields the resource.

<!-- fmt:off -->

```py
@pytest.fixture()
def my_fixture(request):  # Error return
    resource = acquire_resource()
    # snapshot: pytest-fixture-finalizer-callback
    request.addfinalizer(resource.release)
    return resource


@pytest.fixture()
def my_fixture(request):  # Error yield
    resource = acquire_resource()
    # error: [pytest-fixture-finalizer-callback] "Use `yield` instead of `request.addfinalizer`"
    request.addfinalizer(resource.release)
    yield resource
    resource  # prevent PT022

```

```snapshot
error[PT021]: Use `yield` instead of `request.addfinalizer`
  --> src/mdtest_snippet.py:49:5
   |
49 |     request.addfinalizer(resource.release)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->
