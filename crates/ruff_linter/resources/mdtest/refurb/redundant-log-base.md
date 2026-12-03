# `redundant-log-base` (`FURB163`)

```toml
target-version = "py315"
lint.select = ["FURB163"]
```

## Redundant logarithm bases

An explicit base of 2 or 10 can be replaced with `math.log2` or `math.log10`; those fixes are
unsafe because rounding can differ. Removing an explicit `math.e` base is safe for an ordinary
argument.

<!-- fmt:off -->

```py
import math

# snapshot: redundant-log-base
math.log(1, 2)
# snapshot: redundant-log-base
math.log(1, 10)
# snapshot: redundant-log-base
math.log(1, math.e)

```

```snapshot
error[FURB163]: Prefer `math.log2(1)` over `math.log` with a redundant base
 --> src/mdtest_snippet.py:4:1
  |
4 | math.log(1, 2)
  | ^^^^^^^^^^^^^^
help: Replace with `math.log2(1)`
  |
3 | # snapshot: redundant-log-base
  - math.log(1, 2)
4 + math.log2(1)
5 | # snapshot: redundant-log-base
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB163]: Prefer `math.log10(1)` over `math.log` with a redundant base
 --> src/mdtest_snippet.py:6:1
  |
6 | math.log(1, 10)
  | ^^^^^^^^^^^^^^^
help: Replace with `math.log10(1)`
  |
5 | # snapshot: redundant-log-base
  - math.log(1, 10)
6 + math.log10(1)
7 | # snapshot: redundant-log-base
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB163]: Prefer `math.log(1)` over `math.log` with a redundant base
 --> src/mdtest_snippet.py:8:1
  |
8 | math.log(1, math.e)
  | ^^^^^^^^^^^^^^^^^^^
help: Replace with `math.log(1)`
  |
7 | # snapshot: redundant-log-base
  - math.log(1, math.e)
8 + math.log(1)
9 |
  |
```

<!-- fmt:on -->

The same replacements apply to another argument expression and to floating-point base literals
equal to 2 or 10.

<!-- fmt:off -->

```py
foo = ...
# error: [redundant-log-base] "Prefer `math.log2(foo)` over `math.log` with a redundant base"
math.log(foo, 2)
# error: [redundant-log-base] "Prefer `math.log10(foo)` over `math.log` with a redundant base"
math.log(foo, 10)
# error: [redundant-log-base] "Prefer `math.log(foo)` over `math.log` with a redundant base"
math.log(foo, math.e)
# error: [redundant-log-base] "Prefer `math.log2(1)` over `math.log` with a redundant base"
math.log(1, 2.0)
# error: [redundant-log-base] "Prefer `math.log10(1)` over `math.log` with a redundant base"
math.log(1, 10.0)

```

<!-- fmt:on -->

Existing specialized calls, other or indirect bases, keyword arguments, and an unrelated `log`
function are not matched.

<!-- fmt:off -->

```py
math.log2(1)
math.log10(1)
math.log(1)
math.log(1, 3)
math.log(1, math.pi)

two = 2
math.log(1, two)

ten = 10
math.log(1, ten)

e = math.e
math.log(1, e)

math.log2(1, 10)  # math.log2 takes only one argument.
math.log10(1, 2)  # math.log10 takes only one argument.

math.log(1, base=2)  # math.log does not accept keyword arguments.


def log(*args):
    print(f"Logging: {args}")


log(1, 2)
log(1, 10)
log(1, math.e)

math.log(1, 2.0001)
math.log(1, 10.0001)

```

<!-- fmt:on -->

A yielded argument remains parenthesized when the explicit natural-logarithm base is removed
([#18747](https://github.com/astral-sh/ruff/issues/18747)).

<!-- fmt:off -->

```py
def log():
    # snapshot: redundant-log-base
    yield math.log((yield), math.e)


def log():
    # snapshot: redundant-log-base
    yield math.log((yield from x), math.e)

```

```snapshot
error[FURB163]: Prefer `math.log(yield)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:56:11
   |
56 |     yield math.log((yield), math.e)
   |           ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `math.log(yield)`
   |
55 |     # snapshot: redundant-log-base
   -     yield math.log((yield), math.e)
56 +     yield math.log((yield))
57 |
   |


error[FURB163]: Prefer `math.log(yield from x)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:61:11
   |
61 |     yield math.log((yield from x), math.e)
   |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `math.log(yield from x)`
   |
60 |     # snapshot: redundant-log-base
   -     yield math.log((yield from x), math.e)
61 +     yield math.log((yield from x))
62 |
   |
```

<!-- fmt:on -->

Comments inside the call are removed, so each multiline layout has an unsafe fix
([#18639](https://github.com/astral-sh/ruff/issues/18639)).

<!-- fmt:off -->

```py
# snapshot: redundant-log-base
math.log(1, 10 # comment
         )

# snapshot: redundant-log-base
math.log(1,
         10 # comment
         )

# snapshot: redundant-log-base
math.log(1 # comment
         , # comment
         10 # comment
         )

# snapshot: redundant-log-base
math.log(
    1 # comment
    ,
    10 # comment
)

```

```snapshot
error[FURB163]: Prefer `math.log10(1)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:64:1
   |
64 | / math.log(1, 10 # comment
65 | |          )
   | |__________^
help: Replace with `math.log10(1)`
   |
63 | # snapshot: redundant-log-base
   - math.log(1, 10 # comment
   -          )
64 + math.log10(1)
65 |
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB163]: Prefer `math.log10(1)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:68:1
   |
68 | / math.log(1,
69 | |          10 # comment
70 | |          )
   | |__________^
help: Replace with `math.log10(1)`
   |
67 | # snapshot: redundant-log-base
   - math.log(1,
   -          10 # comment
   -          )
68 + math.log10(1)
69 |
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB163]: Prefer `math.log10(1)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:73:1
   |
73 | / math.log(1 # comment
74 | |          , # comment
75 | |          10 # comment
76 | |          )
   | |__________^
help: Replace with `math.log10(1)`
   |
72 | # snapshot: redundant-log-base
   - math.log(1 # comment
   -          , # comment
   -          10 # comment
   -          )
73 + math.log10(1)
74 |
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB163]: Prefer `math.log10(1)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:79:1
   |
79 | / math.log(
80 | |     1 # comment
81 | |     ,
82 | |     10 # comment
83 | | )
   | |_^
help: Replace with `math.log10(1)`
   |
78 | # snapshot: redundant-log-base
   - math.log(
   -     1 # comment
   -     ,
   -     10 # comment
   - )
79 + math.log10(1)
80 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Scientific-notation arguments keep their source text in the specialized call.

<!-- fmt:off -->

```py
# snapshot: redundant-log-base
math.log(4.13e223, 2)
# error: [redundant-log-base] "Prefer `math.log10(4.14e223)` over `math.log` with a redundant base"
math.log(4.14e223, 10)

```

```snapshot
error[FURB163]: Prefer `math.log2(4.13e223)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:86:1
   |
86 | math.log(4.13e223, 2)
   | ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `math.log2(4.13e223)`
   |
85 | # snapshot: redundant-log-base
   - math.log(4.13e223, 2)
86 + math.log2(4.13e223)
87 | # error: [redundant-log-base] "Prefer `math.log10(4.14e223)` over `math.log` with a redundant base"
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Removing `math.e` from a call with a starred argument is unsafe because the call semantics can
change.

<!-- fmt:off -->

```py
def print_log(*args):
    try:
        # snapshot: redundant-log-base
        print(math.log(*args, math.e))
    except TypeError as e:
        print(repr(e))

```

```snapshot
error[FURB163]: Prefer `math.log(*args)` over `math.log` with a redundant base
  --> src/mdtest_snippet.py:93:15
   |
93 |         print(math.log(*args, math.e))
   |               ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `math.log(*args)`
   |
92 |         # snapshot: redundant-log-base
   -         print(math.log(*args, math.e))
93 +         print(math.log(*args))
94 |     except TypeError as e:
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
