# `unnecessary-list-comprehension-set` (`C403`)

```toml
target-version = "py315"
lint.select = ["C403"]
```

## List comprehensions passed to set

A list comprehension passed to `set` can be rewritten as a set comprehension.

```py
# snapshot: unnecessary-list-comprehension-set
s = set([x for x in range(3)])
# snapshot: unnecessary-list-comprehension-set
s = set(
    [x for x in range(3)]
)
```

```snapshot
error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
 --> src/mdtest_snippet.py:2:5
  |
2 | s = set([x for x in range(3)])
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
  |
1 | # snapshot: unnecessary-list-comprehension-set
  - s = set([x for x in range(3)])
2 + s = {x for x in range(3)}
3 | # snapshot: unnecessary-list-comprehension-set
  |
note: This is an unsafe fix and may change runtime behavior


error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
 --> src/mdtest_snippet.py:4:5
  |
4 |   s = set(
  |  _____^
5 | |     [x for x in range(3)]
6 | | )
  | |_^
help: Rewrite as a set comprehension
  |
3 | # snapshot: unnecessary-list-comprehension-set
  - s = set(
  -     [x for x in range(3)]
  - )
4 + s = {
5 +     x for x in range(3)
6 + }
7 | # snapshot: unnecessary-list-comprehension-set
  |
note: This is an unsafe fix and may change runtime behavior
```

Comments attached to the outer call and inside the comprehension receive distinct unsafe edits.

```py
# snapshot: unnecessary-list-comprehension-set
s = set(  # comment
    [x for x in range(3)]
)

# snapshot: unnecessary-list-comprehension-set
s = set([  # comment
    x for x in range(3)
])
```

```snapshot
error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:8:5
   |
 8 |   s = set(  # comment
   |  _____^
 9 | |     [x for x in range(3)]
10 | | )
   | |_^
help: Rewrite as a set comprehension
   |
7  | # snapshot: unnecessary-list-comprehension-set
   - s = set(  # comment
   -     [x for x in range(3)]
   - )
8  + s = {  # comment
9  +     x for x in range(3)
10 + }
11 |
   |
note: This is an unsafe fix and may change runtime behavior


error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:13:5
   |
13 |   s = set([  # comment
   |  _____^
14 | |     x for x in range(3)
15 | | ])
   | |__^
help: Rewrite as a set comprehension
   |
12 | # snapshot: unnecessary-list-comprehension-set
   - s = set([  # comment
13 + s = {  # comment
14 |     x for x in range(3)
   - ])
15 + }
16 | # snapshot: unnecessary-list-comprehension-set
   |
note: This is an unsafe fix and may change runtime behavior
```

Redundant surrounding parentheses are removed.

```py
# snapshot: unnecessary-list-comprehension-set
s = set(([x for x in range(3)]))

# snapshot: unnecessary-list-comprehension-set
s = set(((([x for x in range(3)]))))
```

```snapshot
error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:17:5
   |
17 | s = set(([x for x in range(3)]))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
   |
16 | # snapshot: unnecessary-list-comprehension-set
   - s = set(([x for x in range(3)]))
17 + s = {x for x in range(3)}
18 |
   |
note: This is an unsafe fix and may change runtime behavior


error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:20:5
   |
20 | s = set(((([x for x in range(3)]))))
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
   |
19 | # snapshot: unnecessary-list-comprehension-set
   - s = set(((([x for x in range(3)]))))
20 + s = {x for x in range(3)}
21 | # snapshot: unnecessary-list-comprehension-set
   |
note: This is an unsafe fix and may change runtime behavior
```

Comments attached to discarded parentheses are removed while comprehension comments are preserved.

```py
# snapshot: unnecessary-list-comprehension-set
s = set( # outer set comment
( # inner paren comment - not preserved
((
[ # comprehension comment
 x for x in range(3)]
 ))))
```

```snapshot
error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:22:5
   |
22 |   s = set( # outer set comment
   |  _____^
23 | | ( # inner paren comment - not preserved
24 | | ((
25 | | [ # comprehension comment
26 | |  x for x in range(3)]
27 | |  ))))
   | |_____^
help: Rewrite as a set comprehension
   |
21 | # snapshot: unnecessary-list-comprehension-set
   - s = set( # outer set comment
   - ( # inner paren comment - not preserved
   - ((
   - [ # comprehension comment
   -  x for x in range(3)]
   -  ))))
22 + s = { # outer set comment
23 +  # comprehension comment
24 +  x for x in range(3)}
25 | # snapshot: unnecessary-list-comprehension-set
   |
note: This is an unsafe fix and may change runtime behavior
```

A trailing comma in the call is handled too.

```py
# snapshot: unnecessary-list-comprehension-set
s = set([x for x in range(3)],)

```

```snapshot
error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
  --> src/mdtest_snippet.py:29:5
   |
29 | s = set([x for x in range(3)],)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
   |
28 | # snapshot: unnecessary-list-comprehension-set
   - s = set([x for x in range(3)],)
29 + s = {x for x in range(3)}
   |
note: This is an unsafe fix and may change runtime behavior
```

## Unpacking comprehensions

Python 3.15 unpacking list comprehensions are recognized too.

```py
xs = [[1], [2]]

# snapshot: unnecessary-list-comprehension-set
set([*x for x in xs])

```

```snapshot
error[C403]: Unnecessary list comprehension (rewrite as a set comprehension)
 --> src/mdtest_snippet.py:4:1
  |
4 | set([*x for x in xs])
  | ^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a set comprehension
  |
3 | # snapshot: unnecessary-list-comprehension-set
  - set([*x for x in xs])
4 + {*x for x in xs}
  |
note: This is an unsafe fix and may change runtime behavior
```
