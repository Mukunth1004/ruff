# `check-and-remove-from-set` (`FURB132`)

```toml
target-version = "py315"
lint.select = ["FURB132"]
```

## Remove a set member if present

Checking membership before removing the same member from a known set can use `discard` instead.
The fix is unsafe. A dictionary receiver is not treated as a set, while an annotated set is
recognized.

<!-- fmt:off -->

```py
from typing import Set
from some.package.name import foo, bar


s = set()
s2 = {}
s3: set[int] = foo()


# snapshot: check-and-remove-from-set
if "x" in s:
    s.remove("x")


if "x" in s2:
    s2.remove("x")


# snapshot: check-and-remove-from-set
if "x" in s3:
    s3.remove("x")

```

```snapshot
error[FURB132]: Use `s.discard("x")` instead of check and `remove`
  --> src/mdtest_snippet.py:11:1
   |
11 | / if "x" in s:
12 | |     s.remove("x")
   | |_________________^
help: Replace with `s.discard("x")`
   |
10 | # snapshot: check-and-remove-from-set
   - if "x" in s:
   -     s.remove("x")
11 + s.discard("x")
12 |
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB132]: Use `s3.discard("x")` instead of check and `remove`
  --> src/mdtest_snippet.py:20:1
   |
20 | / if "x" in s3:
21 | |     s3.remove("x")
   | |__________________^
help: Replace with `s3.discard("x")`
   |
19 | # snapshot: check-and-remove-from-set
   - if "x" in s3:
   -     s3.remove("x")
20 + s3.discard("x")
21 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

A name or repeated f-string can serve as the member expression.

<!-- fmt:off -->

```py
var = "y"
# snapshot: check-and-remove-from-set
if var in s:
    s.remove(var)


# snapshot: check-and-remove-from-set
if f"{var}:{var}" in s:
    s.remove(f"{var}:{var}")

```

```snapshot
error[FURB132]: Use `s.discard(var)` instead of check and `remove`
  --> src/mdtest_snippet.py:25:1
   |
25 | / if var in s:
26 | |     s.remove(var)
   | |_________________^
help: Replace with `s.discard(var)`
   |
24 | # snapshot: check-and-remove-from-set
   - if var in s:
   -     s.remove(var)
25 + s.discard(var)
26 |
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB132]: Use `s.discard(f"{var}:{var}")` instead of check and `remove`
  --> src/mdtest_snippet.py:30:1
   |
30 | / if f"{var}:{var}" in s:
31 | |     s.remove(f"{var}:{var}")
   | |____________________________^
help: Replace with `s.discard(f"{var}:{var}")`
   |
29 | # snapshot: check-and-remove-from-set
   - if f"{var}:{var}" in s:
   -     s.remove(f"{var}:{var}")
30 + s.discard(f"{var}:{var}")
31 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Calls used in the membership and removal expressions are not rewritten in these examples.

<!-- fmt:off -->

```py
def identity(x):
    return x


# TODO: FURB132
if identity("x") in s2:
    s2.remove(identity("x"))

```

<!-- fmt:on -->

Mismatched members or receivers, additional statements, an `else`, an already-used `discard`, and
a custom container are also left unchanged.

<!-- fmt:off -->

```py
if "x" in s:
    s.remove("y")

s.discard("x")

s2 = set()

if "x" in s:
    s2.remove("x")

if "x" in s:
    s.remove("x")
    print("removed item")

if bar() in s:
    # bar() might have a side effect
    s.remove(bar())

if "x" in s:
    s.remove("x")
else:
    print("not found")

class Container:
    def remove(self, item) -> None:
        return

    def __contains__(self, other) -> bool:
        return True

c = Container()

if "x" in c:
    c.remove("x")

```

<!-- fmt:on -->
