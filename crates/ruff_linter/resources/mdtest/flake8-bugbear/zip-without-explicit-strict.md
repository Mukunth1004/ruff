# `zip-without-explicit-strict` (`B905`)

```toml
target-version = "py315"
lint.select = ["B905"]
```

## Explicit strictness

A `zip` call with potentially different-length inputs needs an explicit `strict` argument. The fix
inserts `strict=False` and is unsafe because it selects a behavior the original code did not
state. Nested calls are checked independently.

<!-- fmt:off -->

```py
from itertools import count, cycle, repeat
# snapshot: zip-without-explicit-strict
zip("a", "b")
# snapshot: zip-without-explicit-strict
zip("a", "b", *zip("c"))
# snapshot: zip-without-explicit-strict
zip(zip("a", "b"), strict=False)
# snapshot: zip-without-explicit-strict
zip(zip("a", strict=True),"b")

```

```snapshot
error[B905]: `zip()` without an explicit `strict=` parameter
 --> src/mdtest_snippet.py:3:1
  |
3 | zip("a", "b")
  | ^^^^^^^^^^^^^
help: Add explicit value for parameter `strict=`
  |
2 | # snapshot: zip-without-explicit-strict
  - zip("a", "b")
3 + zip("a", "b", strict=False)
4 | # snapshot: zip-without-explicit-strict
  |
note: This is an unsafe fix and may change runtime behavior


error[B905]: `zip()` without an explicit `strict=` parameter
 --> src/mdtest_snippet.py:5:1
  |
5 | zip("a", "b", *zip("c"))
  | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Add explicit value for parameter `strict=`
  |
4 | # snapshot: zip-without-explicit-strict
  - zip("a", "b", *zip("c"))
5 + zip("a", "b", *zip("c"), strict=False)
6 | # snapshot: zip-without-explicit-strict
  |
note: This is an unsafe fix and may change runtime behavior


error[B905]: `zip()` without an explicit `strict=` parameter
 --> src/mdtest_snippet.py:7:5
  |
7 | zip(zip("a", "b"), strict=False)
  |     ^^^^^^^^^^^^^
help: Add explicit value for parameter `strict=`
  |
6 | # snapshot: zip-without-explicit-strict
  - zip(zip("a", "b"), strict=False)
7 + zip(zip("a", "b", strict=False), strict=False)
8 | # snapshot: zip-without-explicit-strict
  |
note: This is an unsafe fix and may change runtime behavior


error[B905]: `zip()` without an explicit `strict=` parameter
 --> src/mdtest_snippet.py:9:1
  |
9 | zip(zip("a", strict=True),"b")
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add explicit value for parameter `strict=`
   |
8  | # snapshot: zip-without-explicit-strict
   - zip(zip("a", strict=True),"b")
9  + zip(zip("a", strict=True),"b", strict=False)
10 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

An explicit `strict` argument and a known infinite iterator are not reported.

<!-- fmt:off -->

```py
zip(range(3), strict=True)
zip("a", "b", strict=False)
zip("a", "b", "c", strict=True)

# OK (infinite iterators).
zip([1, 2, 3], cycle("ABCDEF"))
zip([1, 2, 3], count())
zip([1, 2, 3], repeat(1))
zip([1, 2, 3], repeat(1, None))
zip([1, 2, 3], repeat(1, times=None))

```

<!-- fmt:on -->

A bounded `repeat` may terminate before the other input, so both positional and keyword bounds
need strictness.

<!-- fmt:off -->

```py
# snapshot: zip-without-explicit-strict
zip([1, 2, 3], repeat(1, 1))
# snapshot: zip-without-explicit-strict
zip([1, 2, 3], repeat(1, times=4))

```

```snapshot
error[B905]: `zip()` without an explicit `strict=` parameter
  --> src/mdtest_snippet.py:23:1
   |
23 | zip([1, 2, 3], repeat(1, 1))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add explicit value for parameter `strict=`
   |
22 | # snapshot: zip-without-explicit-strict
   - zip([1, 2, 3], repeat(1, 1))
23 + zip([1, 2, 3], repeat(1, 1), strict=False)
24 | # snapshot: zip-without-explicit-strict
   |
note: This is an unsafe fix and may change runtime behavior


error[B905]: `zip()` without an explicit `strict=` parameter
  --> src/mdtest_snippet.py:25:1
   |
25 | zip([1, 2, 3], repeat(1, times=4))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Add explicit value for parameter `strict=`
   |
24 | # snapshot: zip-without-explicit-strict
   - zip([1, 2, 3], repeat(1, times=4))
25 + zip([1, 2, 3], repeat(1, times=4), strict=False)
26 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

The qualified `builtins.zip` call is not reported here.

<!-- fmt:off -->

```py
import builtins
builtins.zip([1, 2, 3])

```

<!-- fmt:on -->

Zero or one ordinary input cannot have unequal lengths. A starred input may expand to several
iterators and is reported. See [the argument-count
regression](https://github.com/astral-sh/ruff/issues/20997).

<!-- fmt:off -->

```py
zip()
zip(range(3))
# snapshot: zip-without-explicit-strict
zip(*lot_of_iterators)

```

```snapshot
error[B905]: `zip()` without an explicit `strict=` parameter
  --> src/mdtest_snippet.py:33:1
   |
33 | zip(*lot_of_iterators)
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Add explicit value for parameter `strict=`
   |
32 | # snapshot: zip-without-explicit-strict
   - zip(*lot_of_iterators)
33 + zip(*lot_of_iterators, strict=False)
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
