# `none-comparison` (`E711`)

```toml
target-version = "py315"
lint.select = ["E711"]
```

## Comparisons with `None`

Equality and inequality comparisons with `None` are reported. The unsafe fix changes the operator
to `is` or `is not`, regardless of which side contains `None`.

<!-- fmt:off -->

```py
# snapshot: none-comparison
if res == None:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is None`
 --> src/mdtest_snippet.py:2:11
  |
2 | if res == None:
  |           ^^^^
help: Replace with `cond is None`
  |
1 | # snapshot: none-comparison
  - if res == None:
2 + if res is None:
3 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: none-comparison
if res != None:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is not None`
 --> src/mdtest_snippet.py:6:11
  |
6 | if res != None:
  |           ^^^^
help: Replace with `cond is not None`
  |
5 | # snapshot: none-comparison
  - if res != None:
6 + if res is not None:
7 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: none-comparison
if None == res:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is None`
  --> src/mdtest_snippet.py:10:4
   |
10 | if None == res:
   |    ^^^^
help: Replace with `cond is None`
   |
9  | # snapshot: none-comparison
   - if None == res:
10 + if None is res:
11 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: none-comparison
if None != res:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is not None`
  --> src/mdtest_snippet.py:14:4
   |
14 | if None != res:
   |    ^^^^
help: Replace with `cond is not None`
   |
13 | # snapshot: none-comparison
   - if None != res:
14 + if None is not res:
15 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

The same fix applies when the other operand is a subscript.

```py
# snapshot: none-comparison
if res[1] == None:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is None`
  --> src/mdtest_snippet.py:18:14
   |
18 | if res[1] == None:
   |              ^^^^
help: Replace with `cond is None`
   |
17 | # snapshot: none-comparison
   - if res[1] == None:
18 + if res[1] is None:
19 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: none-comparison
if res[1] != None:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is not None`
  --> src/mdtest_snippet.py:22:14
   |
22 | if res[1] != None:
   |              ^^^^
help: Replace with `cond is not None`
   |
21 | # snapshot: none-comparison
   - if res[1] != None:
22 + if res[1] is not None:
23 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: none-comparison
if None != res[1]:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is not None`
  --> src/mdtest_snippet.py:26:4
   |
26 | if None != res[1]:
   |    ^^^^
help: Replace with `cond is not None`
   |
25 | # snapshot: none-comparison
   - if None != res[1]:
26 + if None is not res[1]:
27 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: none-comparison
if None == res[1]:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is None`
  --> src/mdtest_snippet.py:30:4
   |
30 | if None == res[1]:
   |    ^^^^
help: Replace with `cond is None`
   |
29 | # snapshot: none-comparison
   - if None == res[1]:
30 + if None is res[1]:
31 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

Both `None` operands in `x == None != None` are reported separately. Each diagnostic offers the
change to the entire comparison.

```py
# snapshot: none-comparison
# snapshot: none-comparison
if x == None != None:
    pass

```

```snapshot
error[E711]: Comparison to `None` should be `cond is None`
  --> src/mdtest_snippet.py:35:9
   |
35 | if x == None != None:
   |         ^^^^
help: Replace with `cond is None`
   |
34 | # snapshot: none-comparison
   - if x == None != None:
35 + if x is None is not None:
36 |     pass
   |
note: This is an unsafe fix and may change runtime behavior


error[E711]: Comparison to `None` should be `cond is not None`
  --> src/mdtest_snippet.py:35:17
   |
35 | if x == None != None:
   |                 ^^^^
help: Replace with `cond is not None`
   |
34 | # snapshot: none-comparison
   - if x == None != None:
35 + if x is None is not None:
36 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

A `None` comparison at the end of this mixed comparison chain is not reported.

```py
assert x in c > 0 == None

```

<!-- fmt:on -->
