# `not-in-test` (`E713`)

```toml
target-version = "py315"
lint.select = ["E713"]
```

## Negated membership tests

Use `not in` instead of negating an `in` comparison. The safe fix moves the negation into the
comparison operator, including comparisons nested in a larger condition.

<!-- fmt:off -->

```py
# snapshot: not-in-test
if not X in Y:
    pass

```

```snapshot
error[E713]: Test for membership should be `not in`
 --> src/mdtest_snippet.py:2:8
  |
2 | if not X in Y:
  |        ^^^^^^
help: Convert to `not in`
  |
1 | # snapshot: not-in-test
  - if not X in Y:
2 + if X not in Y:
3 |     pass
  |
```

```py
# snapshot: not-in-test
if not X.B in Y:
    pass

```

```snapshot
error[E713]: Test for membership should be `not in`
 --> src/mdtest_snippet.py:6:8
  |
6 | if not X.B in Y:
  |        ^^^^^^^^
help: Convert to `not in`
  |
5 | # snapshot: not-in-test
  - if not X.B in Y:
6 + if X.B not in Y:
7 |     pass
  |
```

```py
# snapshot: not-in-test
if not X in Y and Z == "zero":
    pass

```

```snapshot
error[E713]: Test for membership should be `not in`
  --> src/mdtest_snippet.py:10:8
   |
10 | if not X in Y and Z == "zero":
   |        ^^^^^^
help: Convert to `not in`
   |
9  | # snapshot: not-in-test
   - if not X in Y and Z == "zero":
10 + if X not in Y and Z == "zero":
11 |     pass
   |
```

```py
# snapshot: not-in-test
if X == "zero" or not Y in Z:
    pass

```

```snapshot
error[E713]: Test for membership should be `not in`
  --> src/mdtest_snippet.py:14:23
   |
14 | if X == "zero" or not Y in Z:
   |                       ^^^^^^
help: Convert to `not in`
   |
13 | # snapshot: not-in-test
   - if X == "zero" or not Y in Z:
14 + if X == "zero" or Y not in Z:
15 |     pass
   |
```

When the original condition lacks separating spaces, the fix adds the spacing needed by the
rewritten expression.

```py
# snapshot: not-in-test
assert not('name' in request)or not request['name']

```

```snapshot
error[E713]: Test for membership should be `not in`
  --> src/mdtest_snippet.py:18:12
   |
18 | assert not('name' in request)or not request['name']
   |            ^^^^^^^^^^^^^^^^^
help: Convert to `not in`
   |
17 | # snapshot: not-in-test
   - assert not('name' in request)or not request['name']
18 + assert 'name' not in request or not request['name']
   |
```

<!-- fmt:on -->
