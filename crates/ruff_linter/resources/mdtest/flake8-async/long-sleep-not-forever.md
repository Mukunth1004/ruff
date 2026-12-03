# `long-sleep-not-forever` (`ASYNC116`)

```toml
target-version = "py315"
lint.select = ["ASYNC116"]
```

## Long sleeps

A Trio sleep longer than 24 hours has an unsafe fix to `sleep_forever`. The boundary, nonliteral
values, and unsupported argument types are accepted.

```py
# type: ignore
# ASYNCIO_NO_ERROR - no asyncio.sleep_forever, so check intentionally doesn't trigger.
import math
from math import inf

async def import_trio():
    import trio

    # These examples are probably not meant to ever wake up:
    await trio.sleep(100000)  # snapshot: long-sleep-not-forever

    # 'inf literal' overflow trick
    await trio.sleep(1e999)  # snapshot: long-sleep-not-forever

    await trio.sleep(86399)
    await trio.sleep(86400)
    await trio.sleep(86400.01)  # snapshot: long-sleep-not-forever
    await trio.sleep(86401)  # error: 11 [long-sleep-not-forever] "`trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`"

    await trio.sleep(-1)  # will raise a runtime error
    await trio.sleep(0)  # handled by different check

    # these ones _definitely_ never wake up (TODO)
    await trio.sleep(float("inf"))
    await trio.sleep(math.inf)
    await trio.sleep(inf)

    # don't require inf to be in math (TODO)
    await trio.sleep(np.inf)

    # don't evaluate expressions (TODO)
    one_day = 86401
    await trio.sleep(86400 + 1)
    await trio.sleep(60 * 60 * 24 + 1)
    await trio.sleep(foo())
    await trio.sleep(one_day)
    await trio.sleep(86400 + foo())
    await trio.sleep(86400 + ...)
    await trio.sleep("hello")
    await trio.sleep(...)
```

```snapshot
error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
  --> src/mdtest_snippet.py:10:11
   |
10 |     await trio.sleep(100000)  # snapshot: long-sleep-not-forever
   |           ^^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
   |
9  |     # These examples are probably not meant to ever wake up:
   -     await trio.sleep(100000)  # snapshot: long-sleep-not-forever
10 +     await trio.sleep_forever()  # snapshot: long-sleep-not-forever
11 |
   |
note: This is an unsafe fix and may change runtime behavior


error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
  --> src/mdtest_snippet.py:13:11
   |
13 |     await trio.sleep(1e999)  # snapshot: long-sleep-not-forever
   |           ^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
   |
12 |     # 'inf literal' overflow trick
   -     await trio.sleep(1e999)  # snapshot: long-sleep-not-forever
13 +     await trio.sleep_forever()  # snapshot: long-sleep-not-forever
14 |
   |
note: This is an unsafe fix and may change runtime behavior


error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
  --> src/mdtest_snippet.py:17:11
   |
17 |     await trio.sleep(86400.01)  # snapshot: long-sleep-not-forever
   |           ^^^^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
   |
16 |     await trio.sleep(86400)
   -     await trio.sleep(86400.01)  # snapshot: long-sleep-not-forever
17 +     await trio.sleep_forever()  # snapshot: long-sleep-not-forever
18 |     await trio.sleep(86401)  # error: 11 [long-sleep-not-forever] "`trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`"
   |
note: This is an unsafe fix and may change runtime behavior
```

The check also applies in a synchronous function and within another call.

```py
def not_async_fun():
    import trio

    # does not require the call to be awaited, nor in an async fun
    trio.sleep(86401)  # snapshot: long-sleep-not-forever
    # also checks that we don't break visit_Call
    trio.run(trio.sleep(86401))  # snapshot: long-sleep-not-forever
```

```snapshot
error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
  --> src/mdtest_snippet.py:45:5
   |
45 |     trio.sleep(86401)  # snapshot: long-sleep-not-forever
   |     ^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
   |
44 |     # does not require the call to be awaited, nor in an async fun
   -     trio.sleep(86401)  # snapshot: long-sleep-not-forever
45 +     trio.sleep_forever()  # snapshot: long-sleep-not-forever
46 |     # also checks that we don't break visit_Call
   |
note: This is an unsafe fix and may change runtime behavior


error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
  --> src/mdtest_snippet.py:47:14
   |
47 |     trio.run(trio.sleep(86401))  # snapshot: long-sleep-not-forever
   |              ^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
   |
46 |     # also checks that we don't break visit_Call
   -     trio.run(trio.sleep(86401))  # snapshot: long-sleep-not-forever
47 +     trio.run(trio.sleep_forever())  # snapshot: long-sleep-not-forever
48 | async def import_from_trio():
   |
note: This is an unsafe fix and may change runtime behavior
```

For a directly imported sleep function, the fix imports `sleep_forever` and replaces the reference.

```py
async def import_from_trio():
    from trio import sleep

    # catch from import
    await sleep(86401)  # snapshot: long-sleep-not-forever
```

```snapshot
error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
  --> src/mdtest_snippet.py:52:11
   |
52 |     await sleep(86401)  # snapshot: long-sleep-not-forever
   |           ^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
   |
4  | from math import inf
5  + from trio import sleep_forever
6  |
--------------------------------------------------------------------------------
52 |     # catch from import
   -     await sleep(86401)  # snapshot: long-sleep-not-forever
53 +     await sleep_forever()  # snapshot: long-sleep-not-forever
54 | async def import_anyio():
   |
note: This is an unsafe fix and may change runtime behavior
```

AnyIO has the corresponding sleep and `sleep_forever` behavior.

```py
async def import_anyio():
    import anyio

    # These examples are probably not meant to ever wake up:
    await anyio.sleep(100000)  # snapshot: long-sleep-not-forever

    # 'inf literal' overflow trick
    await anyio.sleep(1e999)  # error: 11 [long-sleep-not-forever] "`anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`"

    await anyio.sleep(86399)
    await anyio.sleep(86400)
    await anyio.sleep(86400.01)  # error: 11 [long-sleep-not-forever] "`anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`"
    await anyio.sleep(86401)  # error: 11 [long-sleep-not-forever] "`anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`"

    await anyio.sleep(-1)  # will raise a runtime error
    await anyio.sleep(0)  # handled by different check

    # these ones _definitely_ never wake up (TODO)
    await anyio.sleep(float("inf"))
    await anyio.sleep(math.inf)
    await anyio.sleep(inf)

    # don't require inf to be in math (TODO)
    await anyio.sleep(np.inf)

    # don't evaluate expressions (TODO)
    one_day = 86401
    await anyio.sleep(86400 + 1)
    await anyio.sleep(60 * 60 * 24 + 1)
    await anyio.sleep(foo())
    await anyio.sleep(one_day)
    await anyio.sleep(86400 + foo())
    await anyio.sleep(86400 + ...)
    await anyio.sleep("hello")
    await anyio.sleep(...)
```

```snapshot
error[ASYNC116]: `anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`
  --> src/mdtest_snippet.py:57:11
   |
57 |     await anyio.sleep(100000)  # snapshot: long-sleep-not-forever
   |           ^^^^^^^^^^^^^^^^^^^
help: Replace with `anyio.sleep_forever()`
   |
56 |     # These examples are probably not meant to ever wake up:
   -     await anyio.sleep(100000)  # snapshot: long-sleep-not-forever
57 +     await anyio.sleep_forever()  # snapshot: long-sleep-not-forever
58 |
   |
note: This is an unsafe fix and may change runtime behavior
```

AnyIO calls are checked in synchronous and nested contexts too.

```py
def not_async_fun():
    import anyio

    # does not require the call to be awaited, nor in an async fun
    anyio.sleep(86401)  # error: 5 [long-sleep-not-forever] "`anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`"
    # also checks that we don't break visit_Call
    anyio.run(anyio.sleep(86401))  # snapshot: long-sleep-not-forever
```

```snapshot
error[ASYNC116]: `anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`
  --> src/mdtest_snippet.py:94:15
   |
94 |     anyio.run(anyio.sleep(86401))  # snapshot: long-sleep-not-forever
   |               ^^^^^^^^^^^^^^^^^^
help: Replace with `anyio.sleep_forever()`
   |
93 |     # also checks that we don't break visit_Call
   -     anyio.run(anyio.sleep(86401))  # snapshot: long-sleep-not-forever
94 +     anyio.run(anyio.sleep_forever())  # snapshot: long-sleep-not-forever
95 | async def import_from_anyio():
   |
note: This is an unsafe fix and may change runtime behavior
```

A directly imported AnyIO sleep function receives an import-and-reference fix.

```py
async def import_from_anyio():
    from anyio import sleep

    # catch from import
    await sleep(86401)  # snapshot: long-sleep-not-forever
```

```snapshot
error[ASYNC116]: `anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`
  --> src/mdtest_snippet.py:99:11
   |
99 |     await sleep(86401)  # snapshot: long-sleep-not-forever
   |           ^^^^^^^^^^^^
help: Replace with `anyio.sleep_forever()`
    |
4   | from math import inf
5   + from anyio import sleep_forever
6   |
--------------------------------------------------------------------------------
99  |     # catch from import
    -     await sleep(86401)  # snapshot: long-sleep-not-forever
100 +     await sleep_forever()  # snapshot: long-sleep-not-forever
101 | async def test_anyio_async116_helpers():
    |
note: This is an unsafe fix and may change runtime behavior
```

AnyIO recognizes the `delay` keyword; Trio recognizes `seconds`.

```py
async def test_anyio_async116_helpers():
    import anyio

    await anyio.sleep(delay=1)  # OK
    await anyio.sleep(seconds=1)  # OK

    await anyio.sleep(delay=86401)  # snapshot: long-sleep-not-forever
    await anyio.sleep(seconds=86401)  # OK

async def test_trio_async116_helpers():
    import trio

    await trio.sleep(seconds=1)  # OK
    await trio.sleep(delay=1)  # OK

    await trio.sleep(seconds=86401)  # snapshot: long-sleep-not-forever
    await trio.sleep(delay=86401)  # OK
```

```snapshot
error[ASYNC116]: `anyio.sleep()` with >24 hour interval should usually be `anyio.sleep_forever()`
   --> src/mdtest_snippet.py:106:11
    |
106 |     await anyio.sleep(delay=86401)  # snapshot: long-sleep-not-forever
    |           ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `anyio.sleep_forever()`
    |
105 |
    -     await anyio.sleep(delay=86401)  # snapshot: long-sleep-not-forever
106 +     await anyio.sleep_forever()  # snapshot: long-sleep-not-forever
107 |     await anyio.sleep(seconds=86401)  # OK
    |
note: This is an unsafe fix and may change runtime behavior


error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
   --> src/mdtest_snippet.py:115:11
    |
115 |     await trio.sleep(seconds=86401)  # snapshot: long-sleep-not-forever
    |           ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
    |
114 |
    -     await trio.sleep(seconds=86401)  # snapshot: long-sleep-not-forever
115 +     await trio.sleep_forever()  # snapshot: long-sleep-not-forever
116 |     await trio.sleep(delay=86401)  # OK
    |
note: This is an unsafe fix and may change runtime behavior
```

Integers beyond the usual machine range are still compared against the threshold.

```py
async def _():
    import trio
    from trio import sleep

    # snapshot: long-sleep-not-forever
    await sleep(18446744073709551616)
    # snapshot: long-sleep-not-forever
    await trio.sleep(99999999999999999999)

```

```snapshot
error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
   --> src/mdtest_snippet.py:122:11
    |
122 |     await sleep(18446744073709551616)
    |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
    |
121 |     # snapshot: long-sleep-not-forever
    -     await sleep(18446744073709551616)
122 +     await trio.sleep_forever()
123 |     # snapshot: long-sleep-not-forever
    |
note: This is an unsafe fix and may change runtime behavior


error[ASYNC116]: `trio.sleep()` with >24 hour interval should usually be `trio.sleep_forever()`
   --> src/mdtest_snippet.py:124:11
    |
124 |     await trio.sleep(99999999999999999999)
    |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `trio.sleep_forever()`
    |
123 |     # snapshot: long-sleep-not-forever
    -     await trio.sleep(99999999999999999999)
124 +     await trio.sleep_forever()
    |
note: This is an unsafe fix and may change runtime behavior
```
