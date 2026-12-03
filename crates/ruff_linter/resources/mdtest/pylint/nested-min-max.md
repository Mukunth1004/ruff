# `nested-min-max` (`PLW3301`)

```toml
target-version = "py315"
lint.select = ["PLW3301"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Flattening nested calls

<!-- fmt:off -->

Ruff reports nested calls to the same builtin `min` and offers an unsafe flattening fix. A nested
`max` is not merged with `min`.

```py
min(1, 2, 3)
# snapshot: nested-min-max
min(1, min(2, 3))
# snapshot: nested-min-max
# snapshot: nested-min-max
min(1, min(2, min(3, 4)))
# snapshot: nested-min-max
min(1, foo("a", "b"), min(3, 4))
min(1, max(2, 3))
```

```snapshot
error[PLW3301]: Nested `min` calls can be flattened
 --> src/mdtest_snippet.py:3:1
  |
3 | min(1, min(2, 3))
  | ^^^^^^^^^^^^^^^^^
help: Flatten nested `min` calls
  |
2 | # snapshot: nested-min-max
  - min(1, min(2, 3))
3 + min(1, 2, 3)
4 | # snapshot: nested-min-max
  |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `min` calls can be flattened
 --> src/mdtest_snippet.py:6:1
  |
6 | min(1, min(2, min(3, 4)))
  | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `min` calls
  |
5 | # snapshot: nested-min-max
  - min(1, min(2, min(3, 4)))
6 + min(1, 2, 3, 4)
7 | # snapshot: nested-min-max
  |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `min` calls can be flattened
 --> src/mdtest_snippet.py:6:8
  |
6 | min(1, min(2, min(3, 4)))
  |        ^^^^^^^^^^^^^^^^^
help: Flatten nested `min` calls
  |
5 | # snapshot: nested-min-max
  - min(1, min(2, min(3, 4)))
6 + min(1, min(2, 3, 4))
7 | # snapshot: nested-min-max
  |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `min` calls can be flattened
 --> src/mdtest_snippet.py:8:1
  |
8 | min(1, foo("a", "b"), min(3, 4))
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `min` calls
  |
7 | # snapshot: nested-min-max
  - min(1, foo("a", "b"), min(3, 4))
8 + min(1, foo("a", "b"), 3, 4)
9 | min(1, max(2, 3))
  |
note: This is an unsafe fix and may change runtime behavior
```

The same behavior applies to nested `max` calls, including multiple overlapping diagnostics for
deeply nested calls.

```py
max(1, 2, 3)
# snapshot: nested-min-max
max(1, max(2, 3))
# snapshot: nested-min-max
# snapshot: nested-min-max
max(1, max(2, max(3, 4)))
# snapshot: nested-min-max
max(1, foo("a", "b"), max(3, 4))

```

```snapshot
error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:12:1
   |
12 | max(1, max(2, 3))
   | ^^^^^^^^^^^^^^^^^
help: Flatten nested `max` calls
   |
11 | # snapshot: nested-min-max
   - max(1, max(2, 3))
12 + max(1, 2, 3)
13 | # snapshot: nested-min-max
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:15:1
   |
15 | max(1, max(2, max(3, 4)))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `max` calls
   |
14 | # snapshot: nested-min-max
   - max(1, max(2, max(3, 4)))
15 + max(1, 2, 3, 4)
16 | # snapshot: nested-min-max
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:15:8
   |
15 | max(1, max(2, max(3, 4)))
   |        ^^^^^^^^^^^^^^^^^
help: Flatten nested `max` calls
   |
14 | # snapshot: nested-min-max
   - max(1, max(2, max(3, 4)))
15 + max(1, max(2, 3, 4))
16 | # snapshot: nested-min-max
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:17:1
   |
17 | max(1, foo("a", "b"), max(3, 4))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `max` calls
   |
16 | # snapshot: nested-min-max
   - max(1, foo("a", "b"), max(3, 4))
17 + max(1, foo("a", "b"), 3, 4)
18 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Keyword arguments prevent flattening at that call, but a separate nested call without keywords can
still be merged.

```py
min(1, min(2, 3), key=test)
min(1, min(2, 3, key=test))
# snapshot: nested-min-max
min(1, min(2, 3, key=test), min(4, 5))

```

```snapshot
error[PLW3301]: Nested `min` calls can be flattened
  --> src/mdtest_snippet.py:22:1
   |
22 | min(1, min(2, 3, key=test), min(4, 5))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `min` calls
   |
21 | # snapshot: nested-min-max
   - min(1, min(2, 3, key=test), min(4, 5))
22 + min(1, min(2, 3, key=test), 4, 5)
23 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Flattening a multiline call can remove comments; the fix remains unsafe.

```py
# snapshot: nested-min-max
min(
    1,  # This is a comment.
    min(2, 3),
)

```

```snapshot
error[PLW3301]: Nested `min` calls can be flattened
  --> src/mdtest_snippet.py:25:1
   |
25 | / min(
26 | |     1,  # This is a comment.
27 | |     min(2, 3),
28 | | )
   | |_^
help: Flatten nested `min` calls
   |
24 | # snapshot: nested-min-max
   - min(
   -     1,  # This is a comment.
   -     min(2, 3),
   - )
25 + min(1, 2, 3)
26 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A single iterable argument or generator expression is unpacked into the flattened call.

```py
# snapshot: nested-min-max
min(1, min(a))
# snapshot: nested-min-max
min(1, min(i for i in range(10)))
# snapshot: nested-min-max
max(1, max(a))
# snapshot: nested-min-max
max(1, max(i for i in range(10)))

```

```snapshot
error[PLW3301]: Nested `min` calls can be flattened
  --> src/mdtest_snippet.py:31:1
   |
31 | min(1, min(a))
   | ^^^^^^^^^^^^^^
help: Flatten nested `min` calls
   |
30 | # snapshot: nested-min-max
   - min(1, min(a))
31 + min(1, *a)
32 | # snapshot: nested-min-max
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `min` calls can be flattened
  --> src/mdtest_snippet.py:33:1
   |
33 | min(1, min(i for i in range(10)))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `min` calls
   |
32 | # snapshot: nested-min-max
   - min(1, min(i for i in range(10)))
33 + min(1, *(i for i in range(10)))
34 | # snapshot: nested-min-max
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:35:1
   |
35 | max(1, max(a))
   | ^^^^^^^^^^^^^^
help: Flatten nested `max` calls
   |
34 | # snapshot: nested-min-max
   - max(1, max(a))
35 + max(1, *a)
36 | # snapshot: nested-min-max
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:37:1
   |
37 | max(1, max(i for i in range(10)))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `max` calls
   |
36 | # snapshot: nested-min-max
   - max(1, max(i for i in range(10)))
37 + max(1, *(i for i in range(10)))
38 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A single-argument outer call is left unchanged when flattening is not appropriate.

```py
tuples_list = [
    (1, 2),
    (2, 3),
    (3, 4),
    (4, 5),
    (5, 6),
]

min(min(tuples_list))
max(max(tuples_list))

```

Starred arguments and qualified builtin references are handled too.

```py
# snapshot: nested-min-max
max(1, max(*a))

import builtins
# snapshot: nested-min-max
builtins.min(1, min(2, 3))

```

```snapshot
error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:51:1
   |
51 | max(1, max(*a))
   | ^^^^^^^^^^^^^^^
help: Flatten nested `max` calls
   |
50 | # snapshot: nested-min-max
   - max(1, max(*a))
51 + max(1, *a)
52 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW3301]: Nested `min` calls can be flattened
  --> src/mdtest_snippet.py:55:1
   |
55 | builtins.min(1, min(2, 3))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Flatten nested `min` calls
   |
54 | # snapshot: nested-min-max
   - builtins.min(1, min(2, 3))
55 + builtins.min(1, 2, 3)
56 |
   |
note: This is an unsafe fix and may change runtime behavior
```

For a generator expression used among other arguments, the fix introduces an unpacking operator. An
already unpacked generator is accepted.

```py

# snapshot: nested-min-max
max_word_len = max(
    max(len(word) for word in "blah blah blah".split(" ")),
    len("Done!"),
)

max_word_len = max(
    *(len(word) for word in "blah blah blah".split(" ")),
    len("Done!"),
)

```

```snapshot
error[PLW3301]: Nested `max` calls can be flattened
  --> src/mdtest_snippet.py:59:16
   |
59 |   max_word_len = max(
   |  ________________^
60 | |     max(len(word) for word in "blah blah blah".split(" ")),
61 | |     len("Done!"),
62 | | )
   | |_^
help: Flatten nested `max` calls
   |
58 | # snapshot: nested-min-max
   - max_word_len = max(
   -     max(len(word) for word in "blah blah blah".split(" ")),
   -     len("Done!"),
   - )
59 + max_word_len = max(*(len(word) for word in "blah blah blah".split(" ")), len("Done!"))
60 |
   |
note: This is an unsafe fix and may change runtime behavior
```

An outer call with one argument and an inner call with several arguments is not reported.

```py

min(min([2, 3], [4, 1]))
max(max([2, 4], [3, 1]))

```

<!-- fmt:on -->
