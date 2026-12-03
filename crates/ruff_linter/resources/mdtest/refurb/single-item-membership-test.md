# `single-item-membership-test` (`FURB171`)

```toml
target-version = "py315"
lint.select = ["FURB171"]
```

## Single-item literal containers

Membership in a one-item tuple, list, set, or string can be written as an equality comparison. The
fix is unsafe because membership and equality can have different semantics.

<!-- fmt:off -->

```py
# snapshot: single-item-membership-test
if 1 in (1,):
    print("Single-element tuple")

```

```snapshot
error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:2:4
  |
2 | if 1 in (1,):
  |    ^^^^^^^^^
help: Convert to equality test
  |
1 | # snapshot: single-item-membership-test
  - if 1 in (1,):
2 + if 1 == 1:
3 |     print("Single-element tuple")
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: single-item-membership-test
if 1 in [1]:
    print("Single-element list")

```

```snapshot
error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:6:4
  |
6 | if 1 in [1]:
  |    ^^^^^^^^
help: Convert to equality test
  |
5 | # snapshot: single-item-membership-test
  - if 1 in [1]:
6 + if 1 == 1:
7 |     print("Single-element list")
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: single-item-membership-test
if 1 in {1}:
    print("Single-element set")

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:10:4
   |
10 | if 1 in {1}:
   |    ^^^^^^^^
help: Convert to equality test
   |
9  | # snapshot: single-item-membership-test
   - if 1 in {1}:
10 + if 1 == 1:
11 |     print("Single-element set")
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: single-item-membership-test
if "a" in "a":
    print("Single-element string")

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:14:4
   |
14 | if "a" in "a":
   |    ^^^^^^^^^^
help: Convert to equality test
   |
13 | # snapshot: single-item-membership-test
   - if "a" in "a":
14 + if "a" == "a":
15 |     print("Single-element string")
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

`not in` becomes inequality; a separate `not` operator remains outside the rewritten comparison.

<!-- fmt:off -->

```py
# snapshot: single-item-membership-test
if 1 not in (1,):
    print("Check `not in` membership test")

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:18:4
   |
18 | if 1 not in (1,):
   |    ^^^^^^^^^^^^^
help: Convert to inequality test
   |
17 | # snapshot: single-item-membership-test
   - if 1 not in (1,):
18 + if 1 != 1:
19 |     print("Check `not in` membership test")
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: single-item-membership-test
if not 1 in (1,):
    print("Check the negated membership test")

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:22:8
   |
22 | if not 1 in (1,):
   |        ^^^^^^^^^
help: Convert to equality test
   |
21 | # snapshot: single-item-membership-test
   - if not 1 in (1,):
22 + if not 1 == 1:
23 |     print("Check the negated membership test")
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Larger containers, other comparison operators, and a starred set element are left unchanged.

<!-- fmt:off -->

```py
if 1 in (1, 2):
    pass

if 1 in [1, 2]:
    pass

if 1 in {1, 2}:
    pass

if "a" in "ab":
    pass

if 1 == (1,):
    pass

if 1 > [1]:
    pass

if 1 is {1}:
    pass

if "a" == "a":
    pass

if 1 in {*[1]}:
    pass

```

<!-- fmt:on -->

## Comments around the item

Comments and nested parentheses around the single item are handled by the unsafe rewrite. This
includes membership inside a lambda passed through a chained call. See [the comment
regression](https://github.com/astral-sh/ruff/issues/10063).

<!-- fmt:off -->

```py
# snapshot: single-item-membership-test
_ = a in (
    # Foo
    b,
)

```

```snapshot
error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:2:5
  |
2 |   _ = a in (
  |  _____^
3 | |     # Foo
4 | |     b,
5 | | )
  | |_^
help: Convert to equality test
  |
1 | # snapshot: single-item-membership-test
  - _ = a in (
  -     # Foo
  -     b,
  - )
2 + _ = a == b
3 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: single-item-membership-test
_ = a in (  # Foo1
    (  # Foo2
    # Foo3
        (  # Tuple
            (  # Bar
       (b
        # Bar
        )
  )
       # Foo4
            # Foo5
     ,
       )
        # Foo6
    )
)

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:8:5
   |
 8 |   _ = a in (  # Foo1
   |  _____^
 9 | |     (  # Foo2
10 | |     # Foo3
11 | |         (  # Tuple
12 | |             (  # Bar
13 | |        (b
14 | |         # Bar
15 | |         )
16 | |   )
17 | |        # Foo4
18 | |             # Foo5
19 | |      ,
20 | |        )
21 | |         # Foo6
22 | |     )
23 | | )
   | |_^
help: Convert to equality test
   |
7  | # snapshot: single-item-membership-test
   - _ = a in (  # Foo1
   -     (  # Foo2
   -     # Foo3
   -         (  # Tuple
   -             (  # Bar
8  + _ = a == (  # Bar
9  |        (b
10 |         # Bar
11 |         )
12 |   )
   -        # Foo4
   -             # Foo5
   -      ,
   -        )
   -         # Foo6
   -     )
   - )
13 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
foo = (
    lorem()
        .ipsum()
        # snapshot: single-item-membership-test
        .dolor(lambda sit: sit in (
            # Foo1
            # Foo2
            amet,
        ))
)

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:29:28
   |
29 |           .dolor(lambda sit: sit in (
   |  ____________________________^
30 | |             # Foo1
31 | |             # Foo2
32 | |             amet,
33 | |         ))
   | |_________^
help: Convert to equality test
   |
28 |         # snapshot: single-item-membership-test
   -         .dolor(lambda sit: sit in (
   -             # Foo1
   -             # Foo2
   -             amet,
   -         ))
29 +         .dolor(lambda sit: sit == amet)
30 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
foo = (
    lorem()
        .ipsum()
        # snapshot: single-item-membership-test
        .dolor(lambda sit: sit in (
            (
                # Foo1
                # Foo2
                amet
            ),
        ))
)

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:40:28
   |
40 |           .dolor(lambda sit: sit in (
   |  ____________________________^
41 | |             (
42 | |                 # Foo1
43 | |                 # Foo2
44 | |                 amet
45 | |             ),
46 | |         ))
   | |_________^
help: Convert to equality test
   |
39 |         # snapshot: single-item-membership-test
   -         .dolor(lambda sit: sit in (
   -             (
40 +         .dolor(lambda sit: sit == (
41 |                 # Foo1
42 |                 # Foo2
43 |                 amet
   -             ),
   -         ))
44 +             ))
45 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## NaN and custom equality

A container can recognize an identical NaN object even though NaN is not equal to itself. A custom
`__eq__` can also return a non-boolean value. These examples illustrate why all the suggested
comparisons are unsafe. See [the equality
regression](https://github.com/astral-sh/ruff/issues/20255).

<!-- fmt:off -->

```py
import math

# snapshot: single-item-membership-test
if math.nan in [math.nan]:
    print("This is True")

# snapshot: single-item-membership-test
if math.nan in (math.nan,):
    print("This is True")

# snapshot: single-item-membership-test
if math.nan in {math.nan}:
    print("This is True")

```

```snapshot
error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:4:4
  |
4 | if math.nan in [math.nan]:
  |    ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
  |
3 | # snapshot: single-item-membership-test
  - if math.nan in [math.nan]:
4 + if math.nan == math.nan:
5 |     print("This is True")
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:8:4
  |
8 | if math.nan in (math.nan,):
  |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
  |
7 | # snapshot: single-item-membership-test
  - if math.nan in (math.nan,):
8 + if math.nan == math.nan:
9 |     print("This is True")
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:12:4
   |
12 | if math.nan in {math.nan}:
   |    ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
   |
11 | # snapshot: single-item-membership-test
   - if math.nan in {math.nan}:
12 + if math.nan == math.nan:
13 |     print("This is True")
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
class CustomEq:
    def __eq__(self, other):
        return "custom"

obj = CustomEq()
# snapshot: single-item-membership-test
if obj in [CustomEq()]:
    pass

# snapshot: single-item-membership-test
if obj in (CustomEq(),):
    pass

# snapshot: single-item-membership-test
if obj in {CustomEq()}:
    pass

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:21:4
   |
21 | if obj in [CustomEq()]:
   |    ^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
   |
20 | # snapshot: single-item-membership-test
   - if obj in [CustomEq()]:
21 + if obj == CustomEq():
22 |     pass
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:25:4
   |
25 | if obj in (CustomEq(),):
   |    ^^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
   |
24 | # snapshot: single-item-membership-test
   - if obj in (CustomEq(),):
25 + if obj == CustomEq():
26 |     pass
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:29:4
   |
29 | if obj in {CustomEq()}:
   |    ^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
   |
28 | # snapshot: single-item-membership-test
   - if obj in {CustomEq()}:
29 + if obj == CustomEq():
30 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Set constructors

The same check recognizes singleton literals passed to `set` or `frozenset`, including nested
constructors.

<!-- fmt:off -->

```py
# snapshot: single-item-membership-test
if 1 in set([1]):
    print("Single-element set")

# snapshot: single-item-membership-test
if 1 in set((1,)):
    print("Single-element set")

# snapshot: single-item-membership-test
if 1 in set({1}):
    print("Single-element set")

```

```snapshot
error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:2:4
  |
2 | if 1 in set([1]):
  |    ^^^^^^^^^^^^^
help: Convert to equality test
  |
1 | # snapshot: single-item-membership-test
  - if 1 in set([1]):
2 + if 1 == 1:
3 |     print("Single-element set")
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:6:4
  |
6 | if 1 in set((1,)):
  |    ^^^^^^^^^^^^^^
help: Convert to equality test
  |
5 | # snapshot: single-item-membership-test
  - if 1 in set((1,)):
6 + if 1 == 1:
7 |     print("Single-element set")
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:10:4
   |
10 | if 1 in set({1}):
   |    ^^^^^^^^^^^^^
help: Convert to equality test
   |
9  | # snapshot: single-item-membership-test
   - if 1 in set({1}):
10 + if 1 == 1:
11 |     print("Single-element set")
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: single-item-membership-test
if 1 in frozenset([1]):
    print("Single-element set")

# error: [single-item-membership-test] "Membership test against single-item container"
if 1 in frozenset((1,)):
    print("Single-element set")

# error: [single-item-membership-test] "Membership test against single-item container"
if 1 in frozenset({1}):
    print("Single-element set")

# snapshot: single-item-membership-test
if 1 in set(set([1])):
    print('Recursive solution')

```

```snapshot
error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:14:4
   |
14 | if 1 in frozenset([1]):
   |    ^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
   |
13 | # snapshot: single-item-membership-test
   - if 1 in frozenset([1]):
14 + if 1 == 1:
15 |     print("Single-element set")
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
  --> src/mdtest_snippet.py:26:4
   |
26 | if 1 in set(set([1])):
   |    ^^^^^^^^^^^^^^^^^^
help: Convert to equality test
   |
25 | # snapshot: single-item-membership-test
   - if 1 in set(set([1])):
26 + if 1 == 1:
27 |     print('Recursive solution')
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Multiple elements, invalid constructor arguments, and a generator expression remain unchanged.

<!-- fmt:off -->

```py
if 1 in set((1, 2)):
    pass

if 1 in set([1, 2]):
    pass

if 1 in set({1, 2}):
    pass

if 1 in frozenset((1, 2)):
    pass

if 1 in frozenset([1, 2]):
    pass

if 1 in frozenset({1, 2}):
    pass

if 1 in set(1,):
    pass

if 1 in set(1,2):
    pass

if 1 in set((x for x in range(2))):
    pass

```

<!-- fmt:on -->

## NaN in set constructors

Wrapping NaN in `set` or `frozenset` still requires an unsafe fix.

<!-- fmt:off -->

```py
import math

# snapshot: single-item-membership-test
if math.nan in set([math.nan]):
    print("This should be marked unsafe")

# snapshot: single-item-membership-test
if math.nan in frozenset([math.nan]):
    print("This should be marked unsafe")

```

```snapshot
error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:4:4
  |
4 | if math.nan in set([math.nan]):
  |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
  |
3 | # snapshot: single-item-membership-test
  - if math.nan in set([math.nan]):
4 + if math.nan == math.nan:
5 |     print("This should be marked unsafe")
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB171]: Membership test against single-item container
 --> src/mdtest_snippet.py:8:4
  |
8 | if math.nan in frozenset([math.nan]):
  |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to equality test
  |
7 | # snapshot: single-item-membership-test
  - if math.nan in frozenset([math.nan]):
8 + if math.nan == math.nan:
9 |     print("This should be marked unsafe")
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
