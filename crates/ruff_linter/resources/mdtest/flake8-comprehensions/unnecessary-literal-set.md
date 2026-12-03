# `unnecessary-literal-set` (`C405`)

```toml
target-version = "py315"
lint.select = ["C405"]
```

## Set literals

A non-empty list or tuple literal passed to `set` can be rewritten as a set literal. Empty list and
tuple arguments simplify to `set()`; a standalone `set()` call is accepted.

```py
# snapshot: unnecessary-literal-set
set([1, 2])
# snapshot: unnecessary-literal-set
set((1, 2))
# snapshot: unnecessary-literal-set
set([])
# snapshot: unnecessary-literal-set
set(())
set()
```

```snapshot
error[C405]: Unnecessary list literal (rewrite as a set literal)
 --> src/mdtest_snippet.py:2:1
  |
2 | set([1, 2])
  | ^^^^^^^^^^^
help: Rewrite as a set literal
  |
1 | # snapshot: unnecessary-literal-set
  - set([1, 2])
2 + {1, 2}
3 | # snapshot: unnecessary-literal-set
  |
note: This is an unsafe fix and may change runtime behavior


error[C405]: Unnecessary tuple literal (rewrite as a set literal)
 --> src/mdtest_snippet.py:4:1
  |
4 | set((1, 2))
  | ^^^^^^^^^^^
help: Rewrite as a set literal
  |
3 | # snapshot: unnecessary-literal-set
  - set((1, 2))
4 + {1, 2}
5 | # snapshot: unnecessary-literal-set
  |
note: This is an unsafe fix and may change runtime behavior


error[C405]: Unnecessary list literal (rewrite as a set literal)
 --> src/mdtest_snippet.py:6:1
  |
6 | set([])
  | ^^^^^^^
help: Rewrite as a set literal
  |
5 | # snapshot: unnecessary-literal-set
  - set([])
6 + set()
7 | # snapshot: unnecessary-literal-set
  |
note: This is an unsafe fix and may change runtime behavior


error[C405]: Unnecessary tuple literal (rewrite as a set literal)
 --> src/mdtest_snippet.py:8:1
  |
8 | set(())
  | ^^^^^^^
help: Rewrite as a set literal
   |
7  | # snapshot: unnecessary-literal-set
   - set(())
8  | set()
9  + set()
10 | # snapshot: unnecessary-literal-set
   |
note: This is an unsafe fix and may change runtime behavior
```

Singleton and multiline literals preserve the required set syntax.

```py
# snapshot: unnecessary-literal-set
set((1,))
# snapshot: unnecessary-literal-set
set((
    1,
))
# snapshot: unnecessary-literal-set
set([
    1,
])
```

```snapshot
error[C405]: Unnecessary tuple literal (rewrite as a set literal)
  --> src/mdtest_snippet.py:11:1
   |
11 | set((1,))
   | ^^^^^^^^^
help: Rewrite as a set literal
   |
10 | # snapshot: unnecessary-literal-set
   - set((1,))
11 + {1}
12 | # snapshot: unnecessary-literal-set
   |
note: This is an unsafe fix and may change runtime behavior


error[C405]: Unnecessary tuple literal (rewrite as a set literal)
  --> src/mdtest_snippet.py:13:1
   |
13 | / set((
14 | |     1,
15 | | ))
   | |__^
help: Rewrite as a set literal
   |
12 | # snapshot: unnecessary-literal-set
   - set((
13 + {
14 |     1,
   - ))
15 + }
16 | # snapshot: unnecessary-literal-set
   |
note: This is an unsafe fix and may change runtime behavior


error[C405]: Unnecessary list literal (rewrite as a set literal)
  --> src/mdtest_snippet.py:17:1
   |
17 | / set([
18 | |     1,
19 | | ])
   | |__^
help: Rewrite as a set literal
   |
16 | # snapshot: unnecessary-literal-set
   - set([
17 + {
18 |     1,
   - ])
19 + }
20 | # snapshot: unnecessary-literal-set
   |
note: This is an unsafe fix and may change runtime behavior
```

A multiline outer call is rewritten too.

```py
# snapshot: unnecessary-literal-set
set(
    (1,)
)
# snapshot: unnecessary-literal-set
set(
    [1,]
)

```

```snapshot
error[C405]: Unnecessary tuple literal (rewrite as a set literal)
  --> src/mdtest_snippet.py:21:1
   |
21 | / set(
22 | |     (1,)
23 | | )
   | |_^
help: Rewrite as a set literal
   |
20 | # snapshot: unnecessary-literal-set
   - set(
   -     (1,)
   - )
21 + {1}
22 | # snapshot: unnecessary-literal-set
   |
note: This is an unsafe fix and may change runtime behavior


error[C405]: Unnecessary list literal (rewrite as a set literal)
  --> src/mdtest_snippet.py:25:1
   |
25 | / set(
26 | |     [1,]
27 | | )
   | |_^
help: Rewrite as a set literal
   |
24 | # snapshot: unnecessary-literal-set
   - set(
   -     [1,]
   - )
25 + {1,}
   |
note: This is an unsafe fix and may change runtime behavior
```
