# `collection-literal-concatenation` (`RUF005`)

```toml
target-version = "py315"
lint.select = ["RUF005"]
```

## Concatenation and unpacking

<!-- fmt:off -->

A concatenation involving a list literal can use iterable unpacking. Ruff reports it without a fix
when replacing the expression would discard a comment.

```py
# snapshot: collection-literal-concatenation
foo + [  # This will be preserved.
]
```

```snapshot
error[RUF005]: Consider `[*foo]` instead of concatenation
 --> src/mdtest_snippet.py:2:1
  |
2 | / foo + [  # This will be preserved.
3 | | ]
  | |_^
help: Replace with `[*foo]`
```

The same restriction applies when the left list already contains an unpacked iterable.

```py
# snapshot: collection-literal-concatenation
[*foo] + [  # This will be preserved.
]
```

```snapshot
error[RUF005]: Consider `[*foo]` instead of concatenation
 --> src/mdtest_snippet.py:5:1
  |
5 | / [*foo] + [  # This will be preserved.
6 | | ]
  | |_^
help: Replace with `[*foo]`
```

Comments within either literal are retained in the example, and the commented concatenation is
diagnosed without a fix.

```py
first = [
    # The order
    1,  # here
    2,  # is
    # extremely
    3,  # critical
    # to preserve
]
# snapshot: collection-literal-concatenation
second = first + [
    # please
    4,
    # don't
    5,
    # touch
    6,
]
```

```snapshot
error[RUF005]: Consider `[*first, 4, 5, 6]` instead of concatenation
  --> src/mdtest_snippet.py:16:10
   |
16 |   second = first + [
   |  __________^
17 | |     # please
18 | |     4,
19 | |     # don't
20 | |     5,
21 | |     # touch
22 | |     6,
23 | | ]
   | |_^
help: Replace with `[*first, 4, 5, 6]`
```

The remaining examples share a callable and ordinary list and tuple bindings.

```py


class Fun:
    words = ("how", "fun!")

    def yay(self):
        return self.words


yay = Fun().yay

foo = [4, 5, 6]
```

An unsafe fix incorporates the other operand into a list or tuple literal.

```py
# snapshot: collection-literal-concatenation
bar = [1, 2, 3] + foo
zoob = tuple(bar)
# snapshot: collection-literal-concatenation
quux = (7, 8, 9) + zoob
```

```snapshot
error[RUF005]: Consider `[1, 2, 3, *foo]` instead of concatenation
  --> src/mdtest_snippet.py:37:7
   |
37 | bar = [1, 2, 3] + foo
   |       ^^^^^^^^^^^^^^^
help: Replace with `[1, 2, 3, *foo]`
   |
36 | # snapshot: collection-literal-concatenation
   - bar = [1, 2, 3] + foo
37 + bar = [1, 2, 3, *foo]
38 | zoob = tuple(bar)
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `(7, 8, 9, *zoob)` instead of concatenation
  --> src/mdtest_snippet.py:40:8
   |
40 | quux = (7, 8, 9) + zoob
   |        ^^^^^^^^^^^^^^^^
help: Replace with `(7, 8, 9, *zoob)`
   |
39 | # snapshot: collection-literal-concatenation
   - quux = (7, 8, 9) + zoob
40 + quux = (7, 8, 9, *zoob)
41 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior
```

The iterable can appear before the literal as well.

```py
# snapshot: collection-literal-concatenation
spam = quux + (10, 11, 12)
spom = list(spam)
# snapshot: collection-literal-concatenation
eggs = spom + [13, 14, 15]
```

```snapshot
error[RUF005]: Consider `(*quux, 10, 11, 12)` instead of concatenation
  --> src/mdtest_snippet.py:42:8
   |
42 | spam = quux + (10, 11, 12)
   |        ^^^^^^^^^^^^^^^^^^^
help: Replace with `(*quux, 10, 11, 12)`
   |
41 | # snapshot: collection-literal-concatenation
   - spam = quux + (10, 11, 12)
42 + spam = (*quux, 10, 11, 12)
43 | spom = list(spam)
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `[*spom, 13, 14, 15]` instead of concatenation
  --> src/mdtest_snippet.py:45:8
   |
45 | eggs = spom + [13, 14, 15]
   |        ^^^^^^^^^^^^^^^^^^^
help: Replace with `[*spom, 13, 14, 15]`
   |
44 | # snapshot: collection-literal-concatenation
   - eggs = spom + [13, 14, 15]
45 + eggs = [*spom, 13, 14, 15]
46 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior
```

Calls and attributes are unpacked without evaluating them twice.

```py
# snapshot: collection-literal-concatenation
elatement = ("we all say",) + yay()
# snapshot: collection-literal-concatenation
excitement = ("we all think",) + Fun().yay()
# snapshot: collection-literal-concatenation
astonishment = ("we all feel",) + Fun.words
```

```snapshot
error[RUF005]: Consider `("we all say", *yay())` instead of concatenation
  --> src/mdtest_snippet.py:47:13
   |
47 | elatement = ("we all say",) + yay()
   |             ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `("we all say", *yay())`
   |
46 | # snapshot: collection-literal-concatenation
   - elatement = ("we all say",) + yay()
47 + elatement = ("we all say", *yay())
48 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `("we all think", *Fun().yay())` instead of concatenation
  --> src/mdtest_snippet.py:49:14
   |
49 | excitement = ("we all think",) + Fun().yay()
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `("we all think", *Fun().yay())`
   |
48 | # snapshot: collection-literal-concatenation
   - excitement = ("we all think",) + Fun().yay()
49 + excitement = ("we all think", *Fun().yay())
50 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `("we all feel", *Fun.words)` instead of concatenation
  --> src/mdtest_snippet.py:51:16
   |
51 | astonishment = ("we all feel",) + Fun.words
   |                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `("we all feel", *Fun.words)`
   |
50 | # snapshot: collection-literal-concatenation
   - astonishment = ("we all feel",) + Fun.words
51 + astonishment = ("we all feel", *Fun.words)
52 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A nested concatenation can produce more than one independently highlighted suggestion.

```py

# snapshot: collection-literal-concatenation
# snapshot: collection-literal-concatenation
chain = ["a", "b", "c"] + eggs + list(("yes", "no", "pants") + zoob)
```

```snapshot
error[RUF005]: Consider iterable unpacking instead of concatenation
  --> src/mdtest_snippet.py:55:9
   |
55 | chain = ["a", "b", "c"] + eggs + list(("yes", "no", "pants") + zoob)
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with iterable unpacking
   |
54 | # snapshot: collection-literal-concatenation
   - chain = ["a", "b", "c"] + eggs + list(("yes", "no", "pants") + zoob)
55 + chain = ["a", "b", "c", *eggs, *list(("yes", "no", "pants") + zoob)]
56 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `("yes", "no", "pants", *zoob)` instead of concatenation
  --> src/mdtest_snippet.py:55:39
   |
55 | chain = ["a", "b", "c"] + eggs + list(("yes", "no", "pants") + zoob)
   |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `("yes", "no", "pants", *zoob)`
   |
54 | # snapshot: collection-literal-concatenation
   - chain = ["a", "b", "c"] + eggs + list(("yes", "no", "pants") + zoob)
55 + chain = ["a", "b", "c"] + eggs + list(("yes", "no", "pants", *zoob))
56 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Empty literals and multiline displays are handled too.

```py

# snapshot: collection-literal-concatenation
baz = () + zoob

# snapshot: collection-literal-concatenation
[] + foo + [
]
```

```snapshot
error[RUF005]: Consider `(*zoob,)` instead of concatenation
  --> src/mdtest_snippet.py:58:7
   |
58 | baz = () + zoob
   |       ^^^^^^^^^
help: Replace with `(*zoob,)`
   |
57 | # snapshot: collection-literal-concatenation
   - baz = () + zoob
58 + baz = (*zoob,)
59 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `[*foo]` instead of concatenation
  --> src/mdtest_snippet.py:61:1
   |
61 | / [] + foo + [
62 | | ]
   | |_^
help: Replace with `[*foo]`
   |
60 | # snapshot: collection-literal-concatenation
   - [] + foo + [
   - ]
61 + [*foo]
62 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Longer chains preserve the order of their operands.

```py

# snapshot: collection-literal-concatenation
pylint_call = [sys.executable, "-m", "pylint"] + args + [path]
# snapshot: collection-literal-concatenation
pylint_call_tuple = (sys.executable, "-m", "pylint") + args + (path, path2)
# snapshot: collection-literal-concatenation
b = a + [2, 3] + [4]
```

```snapshot
error[RUF005]: Consider `[sys.executable, "-m", "pylint", *args, path]` instead of concatenation
  --> src/mdtest_snippet.py:65:15
   |
65 | pylint_call = [sys.executable, "-m", "pylint"] + args + [path]
   |               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `[sys.executable, "-m", "pylint", *args, path]`
   |
64 | # snapshot: collection-literal-concatenation
   - pylint_call = [sys.executable, "-m", "pylint"] + args + [path]
65 + pylint_call = [sys.executable, "-m", "pylint", *args, path]
66 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider iterable unpacking instead of concatenation
  --> src/mdtest_snippet.py:67:21
   |
67 | pylint_call_tuple = (sys.executable, "-m", "pylint") + args + (path, path2)
   |                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with iterable unpacking
   |
66 | # snapshot: collection-literal-concatenation
   - pylint_call_tuple = (sys.executable, "-m", "pylint") + args + (path, path2)
67 + pylint_call_tuple = (sys.executable, "-m", "pylint", *args, path, path2)
68 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `[*a, 2, 3, 4]` instead of concatenation
  --> src/mdtest_snippet.py:69:5
   |
69 | b = a + [2, 3] + [4]
   |     ^^^^^^^^^^^^^^^^
help: Replace with `[*a, 2, 3, 4]`
   |
68 | # snapshot: collection-literal-concatenation
   - b = a + [2, 3] + [4]
69 + b = [*a, 2, 3, 4]
70 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A fix inside an f-string preserves its non-preferred quote style.

```py

# snapshot: collection-literal-concatenation
f"{a() + ['b']}"
```

```snapshot
error[RUF005]: Consider `[*a(), 'b']` instead of concatenation
  --> src/mdtest_snippet.py:72:4
   |
72 | f"{a() + ['b']}"
   |    ^^^^^^^^^^^
help: Replace with `[*a(), 'b']`
   |
71 | # snapshot: collection-literal-concatenation
   - f"{a() + ['b']}"
72 + f"{[*a(), 'b']}"
73 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Concatenating different collection types is not rewritten.

```py

a = (1,) + [2]
a = [1, 2] + (3, 4)
a = ([1, 2, 3] + b) + (4, 5, 6)
```

Slices can be unpacked on either side of a list literal. Index operations are not treated as slices.

```py
# snapshot: collection-literal-concatenation
slicing1 = foo[:1] + [7, 8, 9]
# snapshot: collection-literal-concatenation
slicing2 = [7, 8, 9] + bar[1:]
# snapshot: collection-literal-concatenation
slicing3 = foo[:1] + [7, 8, 9] + bar[1:]
indexing = foo[0] + [7, 8, 9] + bar[1]  # Not changed; looks a little suspect for concatenation.

```

```snapshot
error[RUF005]: Consider `[*foo[:1], 7, 8, 9]` instead of concatenation
  --> src/mdtest_snippet.py:78:12
   |
78 | slicing1 = foo[:1] + [7, 8, 9]
   |            ^^^^^^^^^^^^^^^^^^^
help: Replace with `[*foo[:1], 7, 8, 9]`
   |
77 | # snapshot: collection-literal-concatenation
   - slicing1 = foo[:1] + [7, 8, 9]
78 + slicing1 = [*foo[:1], 7, 8, 9]
79 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `[7, 8, 9, *bar[1:]]` instead of concatenation
  --> src/mdtest_snippet.py:80:12
   |
80 | slicing2 = [7, 8, 9] + bar[1:]
   |            ^^^^^^^^^^^^^^^^^^^
help: Replace with `[7, 8, 9, *bar[1:]]`
   |
79 | # snapshot: collection-literal-concatenation
   - slicing2 = [7, 8, 9] + bar[1:]
80 + slicing2 = [7, 8, 9, *bar[1:]]
81 | # snapshot: collection-literal-concatenation
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF005]: Consider `[*foo[:1], 7, 8, 9, *bar[1:]]` instead of concatenation
  --> src/mdtest_snippet.py:82:12
   |
82 | slicing3 = foo[:1] + [7, 8, 9] + bar[1:]
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `[*foo[:1], 7, 8, 9, *bar[1:]]`
   |
81 | # snapshot: collection-literal-concatenation
   - slicing3 = foo[:1] + [7, 8, 9] + bar[1:]
82 + slicing3 = [*foo[:1], 7, 8, 9, *bar[1:]]
83 | indexing = foo[0] + [7, 8, 9] + bar[1]  # Not changed; looks a little suspect for concatenation.
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
