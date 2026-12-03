# `unnecessary-generator-set` (`C401`)

```toml
target-version = "py315"
lint.select = ["C401"]
```

## Generators passed to set

A transforming generator passed to `set` can be rewritten as a set comprehension.

```py
# snapshot: unnecessary-generator-set
even_nums = set(2 * x for x in range(3))
# snapshot: unnecessary-generator-set
odd_nums = set(
    2 * x + 1 for x in range(3)
)
```

```snapshot
error[C401]: Unnecessary generator (rewrite as a set comprehension)
 --> src/mdtest_snippet.py:2:13
  |
2 | even_nums = set(2 * x for x in range(3))
  |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
  |
1 | # snapshot: unnecessary-generator-set
  - even_nums = set(2 * x for x in range(3))
2 + even_nums = {2 * x for x in range(3)}
3 | # snapshot: unnecessary-generator-set
  |
note: This is an unsafe fix and may change runtime behavior


error[C401]: Unnecessary generator (rewrite as a set comprehension)
 --> src/mdtest_snippet.py:4:12
  |
4 |   odd_nums = set(
  |  ____________^
5 | |     2 * x + 1 for x in range(3)
6 | | )
  | |_^
help: Rewrite as a set comprehension
  |
3 | # snapshot: unnecessary-generator-set
  - odd_nums = set(
4 + odd_nums = {
5 |     2 * x + 1 for x in range(3)
  - )
6 + }
7 | # snapshot: unnecessary-generator-set
  |
note: This is an unsafe fix and may change runtime behavior
```

An identity generator can be replaced with a direct `set` call on the iterable.

```py
# snapshot: unnecessary-generator-set
x = set(x for x in range(3))
# snapshot: unnecessary-generator-set
x = set(
    x for x in range(3)
)
```

```snapshot
error[C401]: Unnecessary generator (rewrite using `set()`)
 --> src/mdtest_snippet.py:8:5
  |
8 | x = set(x for x in range(3))
  |     ^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite using `set()`
  |
7 | # snapshot: unnecessary-generator-set
  - x = set(x for x in range(3))
8 + x = set(range(3))
9 | # snapshot: unnecessary-generator-set
  |
note: This is an unsafe fix and may change runtime behavior


error[C401]: Unnecessary generator (rewrite using `set()`)
  --> src/mdtest_snippet.py:10:5
   |
10 |   x = set(
   |  _____^
11 | |     x for x in range(3)
12 | | )
   | |_^
help: Rewrite using `set()`
   |
9  | # snapshot: unnecessary-generator-set
   - x = set(
   -     x for x in range(3)
   - )
10 + x = set(range(3))
11 | # snapshot: unnecessary-generator-set
   |
note: This is an unsafe fix and may change runtime behavior
```

Extra parentheses around the generator are removed.

```py
# snapshot: unnecessary-generator-set
set((2 * x for x in range(3)))
# snapshot: unnecessary-generator-set
set(((2 * x for x in range(3))))
# snapshot: unnecessary-generator-set
set((((2 * x for x in range(3)))))
```

```snapshot
error[C401]: Unnecessary generator (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:14:1
   |
14 | set((2 * x for x in range(3)))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
   |
13 | # snapshot: unnecessary-generator-set
   - set((2 * x for x in range(3)))
14 + {2 * x for x in range(3)}
15 | # snapshot: unnecessary-generator-set
   |
note: This is an unsafe fix and may change runtime behavior


error[C401]: Unnecessary generator (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:16:1
   |
16 | set(((2 * x for x in range(3))))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
   |
15 | # snapshot: unnecessary-generator-set
   - set(((2 * x for x in range(3))))
16 + {2 * x for x in range(3)}
17 | # snapshot: unnecessary-generator-set
   |
note: This is an unsafe fix and may change runtime behavior


error[C401]: Unnecessary generator (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:18:1
   |
18 | set((((2 * x for x in range(3)))))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
   |
17 | # snapshot: unnecessary-generator-set
   - set((((2 * x for x in range(3)))))
18 + {2 * x for x in range(3)}
19 | # snapshot: unnecessary-generator-set
   |
note: This is an unsafe fix and may change runtime behavior
```

A trailing comma and intervening comments are handled by the unsafe fix.

```py
# snapshot: unnecessary-generator-set
set((0 for _ in []),)
# snapshot: unnecessary-generator-set
set(
    (0 for _ in [])
    # some comments
    ,
    # some more
)

```

```snapshot
error[C401]: Unnecessary generator (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:20:1
   |
20 | set((0 for _ in []),)
   | ^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
   |
19 | # snapshot: unnecessary-generator-set
   - set((0 for _ in []),)
20 + {0 for _ in []}
21 | # snapshot: unnecessary-generator-set
   |
note: This is an unsafe fix and may change runtime behavior


error[C401]: Unnecessary generator (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:22:1
   |
22 | / set(
23 | |     (0 for _ in [])
24 | |     # some comments
25 | |     ,
26 | |     # some more
27 | | )
   | |_^
help: Rewrite as a set comprehension
   |
21 | # snapshot: unnecessary-generator-set
   - set(
   -     (0 for _ in [])
22 + {
23 +     0 for _ in []
24 |     # some comments
   -     ,
   -     # some more
   - )
25 +     }
   |
note: This is an unsafe fix and may change runtime behavior
```

## Unpacking generators

Python 3.15 unpacking generators are recognized too.

```py
xs = [[1], [2]]

# snapshot: unnecessary-generator-set
set(*x for x in xs)

```

```snapshot
error[C401]: Unnecessary generator (rewrite as a set comprehension)
 --> src/mdtest_snippet.py:4:1
  |
4 | set(*x for x in xs)
  | ^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
  |
3 | # snapshot: unnecessary-generator-set
  - set(*x for x in xs)
4 + {*x for x in xs}
  |
note: This is an unsafe fix and may change runtime behavior
```
