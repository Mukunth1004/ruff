# `is-literal` (`F632`)

## Identity comparisons with non-singleton literals

```toml
target-version = "py315"
lint.select = ["F632"]
```

<!-- fmt:off -->

Identity checks between a literal and another expression are rewritten as equality checks; `is not`
becomes inequality.

```py
# snapshot: is-literal
if x is "abc":
    pass

# snapshot: is-literal
if 123 is not y:
    pass

```

```snapshot
error[F632]: Use `==` to compare constant literals
 --> src/mdtest_snippet.py:2:4
  |
2 | if x is "abc":
  |    ^^^^^^^^^^
help: Replace `is` with `==`
  |
1 | # snapshot: is-literal
  - if x is "abc":
2 + if x == "abc":
3 |     pass
  |


error[F632]: Use `!=` to compare constant literals
 --> src/mdtest_snippet.py:6:4
  |
6 | if 123 is not y:
  |    ^^^^^^^^^^^^
help: Replace `is not` with `!=`
  |
5 | # snapshot: is-literal
  - if 123 is not y:
6 + if 123 != y:
7 |     pass
  |
```

The rewrite preserves explicit line continuations and comparisons in chains or nested expressions.

```py
# snapshot: is-literal
if 123 is \
        not y:
    pass

# snapshot: is-literal
if "123" is x < 3:
    pass

# snapshot: is-literal
if "123" != x is 3:
    pass

# snapshot: is-literal
if ("123" != x) is 3:
    pass

# snapshot: is-literal
if "123" != (x is 3):
    pass

```

```snapshot
error[F632]: Use `!=` to compare constant literals
  --> src/mdtest_snippet.py:10:4
   |
10 |   if 123 is \
   |  ____^
11 | |         not y:
   | |_____________^
help: Replace `is not` with `!=`
   |
9  | # snapshot: is-literal
   - if 123 is \
   -         not y:
10 + if 123 != y:
11 |     pass
   |


error[F632]: Use `==` to compare constant literals
  --> src/mdtest_snippet.py:15:4
   |
15 | if "123" is x < 3:
   |    ^^^^^^^^^^^^^^
help: Replace `is` with `==`
   |
14 | # snapshot: is-literal
   - if "123" is x < 3:
15 + if "123" == x < 3:
16 |     pass
   |


error[F632]: Use `==` to compare constant literals
  --> src/mdtest_snippet.py:19:4
   |
19 | if "123" != x is 3:
   |    ^^^^^^^^^^^^^^^
help: Replace `is` with `==`
   |
18 | # snapshot: is-literal
   - if "123" != x is 3:
19 + if "123" != x == 3:
20 |     pass
   |


error[F632]: Use `==` to compare constant literals
  --> src/mdtest_snippet.py:23:4
   |
23 | if ("123" != x) is 3:
   |    ^^^^^^^^^^^^^^^^^
help: Replace `is` with `==`
   |
22 | # snapshot: is-literal
   - if ("123" != x) is 3:
23 + if ("123" != x) == 3:
24 |     pass
   |


error[F632]: Use `==` to compare constant literals
  --> src/mdtest_snippet.py:27:14
   |
27 | if "123" != (x is 3):
   |              ^^^^^^
help: Replace `is` with `==`
   |
26 | # snapshot: is-literal
   - if "123" != (x is 3):
27 + if "123" != (x == 3):
28 |     pass
   |
```

Multiline identity comparisons and independently nested comparisons receive separate edits.

```py
# snapshot: is-literal
{2 is
not ''}

# snapshot: is-literal
{2 is
 not ''}

# snapshot: is-literal
# snapshot: is-literal
if values[1is not None ] is not '-':
    pass

```

```snapshot
error[F632]: Use `!=` to compare constant literals
  --> src/mdtest_snippet.py:31:2
   |
31 |   {2 is
   |  __^
32 | | not ''}
   | |______^
help: Replace `is not` with `!=`
   |
30 | # snapshot: is-literal
   - {2 is
   - not ''}
31 + {2 != ''}
32 |
   |


error[F632]: Use `!=` to compare constant literals
  --> src/mdtest_snippet.py:35:2
   |
35 |   {2 is
   |  __^
36 | |  not ''}
   | |_______^
help: Replace `is not` with `!=`
   |
34 | # snapshot: is-literal
   - {2 is
   -  not ''}
35 + {2 != ''}
36 |
   |


error[F632]: Use `!=` to compare constant literals
  --> src/mdtest_snippet.py:40:4
   |
40 | if values[1is not None ] is not '-':
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `is not` with `!=`
   |
39 | # snapshot: is-literal
   - if values[1is not None ] is not '-':
40 + if values[1is not None ] != '-':
41 |     pass
   |


error[F632]: Use `!=` to compare constant literals
  --> src/mdtest_snippet.py:40:11
   |
40 | if values[1is not None ] is not '-':
   |           ^^^^^^^^^^^^
help: Replace `is not` with `!=`
   |
39 | # snapshot: is-literal
   - if values[1is not None ] is not '-':
40 + if values[1!= None ] is not '-':
41 |     pass
   |
```

The check also reports an identity comparison inside a quoted annotation.

```py
# snapshot: is-literal
variable: "123 is not y"

```

```snapshot
error[F632]: Use `!=` to compare constant literals
  --> src/mdtest_snippet.py:44:12
   |
44 | variable: "123 is not y"
   |            ^^^^^^^^^^^^
help: Replace `is not` with `!=`
   |
43 | # snapshot: is-literal
   - variable: "123 is not y"
44 + variable: "123 != y"
   |
```

<!-- fmt:on -->
