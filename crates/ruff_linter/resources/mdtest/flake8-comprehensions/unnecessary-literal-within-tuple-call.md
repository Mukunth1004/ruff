# `unnecessary-literal-within-tuple-call` (`C409`)

```toml
target-version = "py315"
lint.select = ["C409"]
```

## Tuple construction

A list literal passed to `tuple` can become a tuple literal; an existing tuple literal does not need
the outer call.

```py
# snapshot: unnecessary-literal-within-tuple-call
t1 = tuple([])
# snapshot: unnecessary-literal-within-tuple-call
t2 = tuple([1, 2])
# snapshot: unnecessary-literal-within-tuple-call
t3 = tuple((1, 2))
# snapshot: unnecessary-literal-within-tuple-call
t4 = tuple([
    1,
    2
])
# snapshot: unnecessary-literal-within-tuple-call
t5 = tuple(
    (1, 2)
)
```

```snapshot
error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
 --> src/mdtest_snippet.py:2:6
  |
2 | t1 = tuple([])
  |      ^^^^^^^^^
help: Rewrite as a tuple literal
  |
1 | # snapshot: unnecessary-literal-within-tuple-call
  - t1 = tuple([])
2 + t1 = ()
3 | # snapshot: unnecessary-literal-within-tuple-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
 --> src/mdtest_snippet.py:4:6
  |
4 | t2 = tuple([1, 2])
  |      ^^^^^^^^^^^^^
help: Rewrite as a tuple literal
  |
3 | # snapshot: unnecessary-literal-within-tuple-call
  - t2 = tuple([1, 2])
4 + t2 = (1, 2)
5 | # snapshot: unnecessary-literal-within-tuple-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary tuple literal passed to `tuple()` (remove the outer call to `tuple()`)
 --> src/mdtest_snippet.py:6:6
  |
6 | t3 = tuple((1, 2))
  |      ^^^^^^^^^^^^^
help: Remove the outer call to `tuple()`
  |
5 | # snapshot: unnecessary-literal-within-tuple-call
  - t3 = tuple((1, 2))
6 + t3 = (1, 2)
7 | # snapshot: unnecessary-literal-within-tuple-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
  --> src/mdtest_snippet.py:8:6
   |
 8 |   t4 = tuple([
   |  ______^
 9 | |     1,
10 | |     2
11 | | ])
   | |__^
help: Rewrite as a tuple literal
   |
7  | # snapshot: unnecessary-literal-within-tuple-call
   - t4 = tuple([
8  + t4 = (
9  |     1,
10 |     2
   - ])
11 + )
12 | # snapshot: unnecessary-literal-within-tuple-call
   |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary tuple literal passed to `tuple()` (remove the outer call to `tuple()`)
  --> src/mdtest_snippet.py:13:6
   |
13 |   t5 = tuple(
   |  ______^
14 | |     (1, 2)
15 | | )
   | |_^
help: Remove the outer call to `tuple()`
   |
12 | # snapshot: unnecessary-literal-within-tuple-call
   - t5 = tuple(
   -     (1, 2)
   - )
13 + t5 = (1, 2)
14 | # snapshot: unnecessary-literal-within-tuple-call
   |
note: This is an unsafe fix and may change runtime behavior
```

The unsafe fix removes comments attached to the outer call while preserving comments inside the
literal.

```py
# snapshot: unnecessary-literal-within-tuple-call
tuple(  # comment
    [1, 2]
)

# snapshot: unnecessary-literal-within-tuple-call
tuple([  # comment
    1, 2
])
```

```snapshot
error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
  --> src/mdtest_snippet.py:17:1
   |
17 | / tuple(  # comment
18 | |     [1, 2]
19 | | )
   | |_^
help: Rewrite as a tuple literal
   |
16 | # snapshot: unnecessary-literal-within-tuple-call
   - tuple(  # comment
   -     [1, 2]
   - )
17 + (1, 2)
18 |
   |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
  --> src/mdtest_snippet.py:22:1
   |
22 | / tuple([  # comment
23 | |     1, 2
24 | | ])
   | |__^
help: Rewrite as a tuple literal
   |
21 | # snapshot: unnecessary-literal-within-tuple-call
   - tuple([  # comment
22 + (  # comment
23 |     1, 2
   - ])
24 + )
25 | # snapshot: unnecessary-literal-within-tuple-call
   |
note: This is an unsafe fix and may change runtime behavior
```

Singleton literals preserve their required tuple comma.

```py
# snapshot: unnecessary-literal-within-tuple-call
tuple((
    1,
))

# snapshot: unnecessary-literal-within-tuple-call
t6 = tuple([1])
# snapshot: unnecessary-literal-within-tuple-call
t7 = tuple((1,))
# snapshot: unnecessary-literal-within-tuple-call
t8 = tuple([1,])
```

```snapshot
error[C409]: Unnecessary tuple literal passed to `tuple()` (remove the outer call to `tuple()`)
  --> src/mdtest_snippet.py:26:1
   |
26 | / tuple((
27 | |     1,
28 | | ))
   | |__^
help: Remove the outer call to `tuple()`
   |
25 | # snapshot: unnecessary-literal-within-tuple-call
   - tuple((
26 + (
27 |     1,
   - ))
28 + )
29 |
   |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
  --> src/mdtest_snippet.py:31:6
   |
31 | t6 = tuple([1])
   |      ^^^^^^^^^^
help: Rewrite as a tuple literal
   |
30 | # snapshot: unnecessary-literal-within-tuple-call
   - t6 = tuple([1])
31 + t6 = (1,)
32 | # snapshot: unnecessary-literal-within-tuple-call
   |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary tuple literal passed to `tuple()` (remove the outer call to `tuple()`)
  --> src/mdtest_snippet.py:33:6
   |
33 | t7 = tuple((1,))
   |      ^^^^^^^^^^^
help: Remove the outer call to `tuple()`
   |
32 | # snapshot: unnecessary-literal-within-tuple-call
   - t7 = tuple((1,))
33 + t7 = (1,)
34 | # snapshot: unnecessary-literal-within-tuple-call
   |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
  --> src/mdtest_snippet.py:35:6
   |
35 | t8 = tuple([1,])
   |      ^^^^^^^^^^^
help: Rewrite as a tuple literal
   |
34 | # snapshot: unnecessary-literal-within-tuple-call
   - t8 = tuple([1,])
35 + t8 = (1,)
36 | tuple([x for x in range(5)])
   |
note: This is an unsafe fix and may change runtime behavior
```

Comprehensions and generators are accepted; this rule only rewrites literal arguments.

```py
tuple([x for x in range(5)])
tuple({x for x in range(10)})
tuple(x for x in range(5))
tuple([
    x for x in [1,2,3]
])
tuple( # comment
    [x for x in [1,2,3]]
)
tuple([ # comment
    x for x in range(10)
])
tuple(
    {
        x for x in [1,2,3]
    }
)
```

Trailing commas in the call are handled too.

```py
# snapshot: unnecessary-literal-within-tuple-call
t9 = tuple([1],)
# snapshot: unnecessary-literal-within-tuple-call
t10 = tuple([1, 2],)

```

```snapshot
error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
  --> src/mdtest_snippet.py:54:6
   |
54 | t9 = tuple([1],)
   |      ^^^^^^^^^^^
help: Rewrite as a tuple literal
   |
53 | # snapshot: unnecessary-literal-within-tuple-call
   - t9 = tuple([1],)
54 + t9 = (1,)
55 | # snapshot: unnecessary-literal-within-tuple-call
   |
note: This is an unsafe fix and may change runtime behavior


error[C409]: Unnecessary list literal passed to `tuple()` (rewrite as a tuple literal)
  --> src/mdtest_snippet.py:56:7
   |
56 | t10 = tuple([1, 2],)
   |       ^^^^^^^^^^^^^^
help: Rewrite as a tuple literal
   |
55 | # snapshot: unnecessary-literal-within-tuple-call
   - t10 = tuple([1, 2],)
56 + t10 = (1, 2)
   |
note: This is an unsafe fix and may change runtime behavior
```

## Unpacking comprehensions

A Python 3.15 unpacking list comprehension is accepted.

```py
xs = [[1], [2]]

tuple([*x for x in xs])

```
