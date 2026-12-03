# `batched-without-explicit-strict` (`B911`)

```toml
target-version = "py315"
lint.select = ["B911"]
```

## Explicit batch strictness

`itertools.batched` calls with a potentially finite input should specify `strict`. The rule
reports directly imported calls, including generator and nested-call inputs.

<!-- fmt:off -->

```py
from itertools import batched, count, cycle, repeat
batched(range(3), 1)  # snapshot: batched-without-explicit-strict
batched("abc", 2)  # error: [batched-without-explicit-strict] "`itertools.batched()` without an explicit `strict` parameter"
batched([i for i in range(42)], some_n)  # error: [batched-without-explicit-strict] "`itertools.batched()` without an explicit `strict` parameter"
batched((foo for foo in cycle()))  # snapshot: batched-without-explicit-strict
batched(itertools.batched([1, 2, 3], strict=True))  # snapshot: batched-without-explicit-strict

```

```snapshot
error[B911]: `itertools.batched()` without an explicit `strict` parameter
 --> src/mdtest_snippet.py:2:1
  |
2 | batched(range(3), 1)  # snapshot: batched-without-explicit-strict
  | ^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter


error[B911]: `itertools.batched()` without an explicit `strict` parameter
 --> src/mdtest_snippet.py:5:1
  |
5 | batched((foo for foo in cycle()))  # snapshot: batched-without-explicit-strict
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter


error[B911]: `itertools.batched()` without an explicit `strict` parameter
 --> src/mdtest_snippet.py:6:1
  |
6 | batched(itertools.batched([1, 2, 3], strict=True))  # snapshot: batched-without-explicit-strict
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter
```

<!-- fmt:on -->

A bounded `repeat` is finite. Unpacked keywords do not establish that `strict` was supplied.

<!-- fmt:off -->

```py
batched(repeat(1, 1))  # snapshot: batched-without-explicit-strict
batched(repeat(1, times=4))  # error: [batched-without-explicit-strict] "`itertools.batched()` without an explicit `strict` parameter"
batched([], **kwargs)  # snapshot: batched-without-explicit-strict

```

```snapshot
error[B911]: `itertools.batched()` without an explicit `strict` parameter
 --> src/mdtest_snippet.py:8:1
  |
8 | batched(repeat(1, 1))  # snapshot: batched-without-explicit-strict
  | ^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter


error[B911]: `itertools.batched()` without an explicit `strict` parameter
  --> src/mdtest_snippet.py:10:1
   |
10 | batched([], **kwargs)  # snapshot: batched-without-explicit-strict
   | ^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter
```

<!-- fmt:on -->

A call with no arguments, an explicit `strict`, or a known infinite iterator is not reported.

<!-- fmt:off -->

```py
batched()
batched(range(3), 0, strict=True)
batched(["a", "b"], count, strict=False)
batched(("a", "b", "c"), zip(repeat()), strict=True)
batched(cycle("ABCDEF"), 3)
batched(count(), qux + lorem)
batched(repeat(1), ipsum // 19 @ 0x1)
batched(repeat(1, None))
batched(repeat(1, times=None))

```

<!-- fmt:on -->

Qualified `itertools.batched` calls follow the same rules for finite, nested and bounded inputs.

<!-- fmt:off -->

```py
import itertools
itertools.batched(range(3), 1)  # snapshot: batched-without-explicit-strict
itertools.batched("abc", 2)  # error: [batched-without-explicit-strict] "`itertools.batched()` without an explicit `strict` parameter"
itertools.batched([i for i in range(42)], some_n)  # error: [batched-without-explicit-strict] "`itertools.batched()` without an explicit `strict` parameter"
itertools.batched((foo for foo in cycle()))  # snapshot: batched-without-explicit-strict
itertools.batched(itertools.batched([1, 2, 3], strict=True))  # snapshot: batched-without-explicit-strict

```

```snapshot
error[B911]: `itertools.batched()` without an explicit `strict` parameter
  --> src/mdtest_snippet.py:23:1
   |
23 | itertools.batched(range(3), 1)  # snapshot: batched-without-explicit-strict
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter


error[B911]: `itertools.batched()` without an explicit `strict` parameter
  --> src/mdtest_snippet.py:26:1
   |
26 | itertools.batched((foo for foo in cycle()))  # snapshot: batched-without-explicit-strict
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter


error[B911]: `itertools.batched()` without an explicit `strict` parameter
  --> src/mdtest_snippet.py:27:1
   |
27 | itertools.batched(itertools.batched([1, 2, 3], strict=True))  # snapshot: batched-without-explicit-strict
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter
```

```py
itertools.batched(repeat(1, 1))  # snapshot: batched-without-explicit-strict
itertools.batched(repeat(1, times=4))  # error: [batched-without-explicit-strict] "`itertools.batched()` without an explicit `strict` parameter"
itertools.batched([], **kwargs)  # snapshot: batched-without-explicit-strict

```

```snapshot
error[B911]: `itertools.batched()` without an explicit `strict` parameter
  --> src/mdtest_snippet.py:29:1
   |
29 | itertools.batched(repeat(1, 1))  # snapshot: batched-without-explicit-strict
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter


error[B911]: `itertools.batched()` without an explicit `strict` parameter
  --> src/mdtest_snippet.py:31:1
   |
31 | itertools.batched([], **kwargs)  # snapshot: batched-without-explicit-strict
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add an explicit `strict` parameter
```

<!-- fmt:on -->

The qualified forms also leave explicit strictness and infinite inputs alone.

<!-- fmt:off -->

```py
itertools.batched()
itertools.batched(range(3), 0, strict=True)
itertools.batched(["a", "b"], count, strict=False)
itertools.batched(("a", "b", "c"), zip(repeat()), strict=True)
itertools.batched(cycle("ABCDEF"), 3)
itertools.batched(count(), qux + lorem)
itertools.batched(repeat(1), ipsum // 19 @ 0x1)
itertools.batched(repeat(1, None))
itertools.batched(repeat(1, times=None))

```

<!-- fmt:on -->
