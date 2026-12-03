# `extraneous-parentheses` (`UP034`)

```toml
target-version = "py315"
lint.select = ["UP034"]
```

## Parenthesized call arguments

<!-- fmt:off -->

Ruff safely removes redundant parentheses around a single call argument.

```py
# snapshot: extraneous-parentheses
print(("foo"))
```

```snapshot
error[UP034]: Avoid extraneous parentheses
 --> src/mdtest_snippet.py:2:7
  |
2 | print(("foo"))
  |       ^^^^^^^
help: Remove extraneous parentheses
  |
1 | # snapshot: extraneous-parentheses
  - print(("foo"))
2 + print("foo")
3 |
  |
```

Parentheses inside a string literal are preserved.

```py

# snapshot: extraneous-parentheses
print(("hell((goodbye))o"))
```

```snapshot
error[UP034]: Avoid extraneous parentheses
 --> src/mdtest_snippet.py:5:7
  |
5 | print(("hell((goodbye))o"))
  |       ^^^^^^^^^^^^^^^^^^^^
help: Remove extraneous parentheses
  |
4 | # snapshot: extraneous-parentheses
  - print(("hell((goodbye))o"))
5 + print("hell((goodbye))o")
6 |
  |
```

Additional nested parentheses and non-string literals are handled as well.

```py

# snapshot: extraneous-parentheses
print((("foo")))
```

```snapshot
error[UP034]: Avoid extraneous parentheses
 --> src/mdtest_snippet.py:8:7
  |
8 | print((("foo")))
  |       ^^^^^^^^^
help: Remove extraneous parentheses
  |
7 | # snapshot: extraneous-parentheses
  - print((("foo")))
8 + print(("foo"))
9 |
  |
```

```py

# snapshot: extraneous-parentheses
print((((1))))
```

```snapshot
error[UP034]: Avoid extraneous parentheses
  --> src/mdtest_snippet.py:11:7
   |
11 | print((((1))))
   |       ^^^^^^^
help: Remove extraneous parentheses
   |
10 | # snapshot: extraneous-parentheses
   - print((((1))))
11 + print(((1)))
12 |
   |
```

The argument can itself be a call.

```py

# snapshot: extraneous-parentheses
print(("foo{}".format(1)))
```

```snapshot
error[UP034]: Avoid extraneous parentheses
  --> src/mdtest_snippet.py:14:7
   |
14 | print(("foo{}".format(1)))
   |       ^^^^^^^^^^^^^^^^^^^
help: Remove extraneous parentheses
   |
13 | # snapshot: extraneous-parentheses
   - print(("foo{}".format(1)))
14 + print("foo{}".format(1))
15 |
   |
```

The surrounding call and its argument may span multiple lines.

```py

print(
    # snapshot: extraneous-parentheses
    ("foo{}".format(1))
)
```

```snapshot
error[UP034]: Avoid extraneous parentheses
  --> src/mdtest_snippet.py:18:5
   |
18 |     ("foo{}".format(1))
   |     ^^^^^^^^^^^^^^^^^^^
help: Remove extraneous parentheses
   |
17 |     # snapshot: extraneous-parentheses
   -     ("foo{}".format(1))
18 +     "foo{}".format(1)
19 | )
   |
```

```py

print(
    # snapshot: extraneous-parentheses
    (
        "foo"
    )
)
```

```snapshot
error[UP034]: Avoid extraneous parentheses
  --> src/mdtest_snippet.py:23:5
   |
23 | /     (
24 | |         "foo"
25 | |     )
   | |_____^
help: Remove extraneous parentheses
   |
22 |     # snapshot: extraneous-parentheses
   -     (
23 +     
24 |         "foo"
   -     )
25 +     
26 | )
   |
```

An extra layer can be removed around a `yield` expression while retaining the required parentheses.

```py

def f():
    # snapshot: extraneous-parentheses
    x = int(((yield 1)))
```

```snapshot
error[UP034]: Avoid extraneous parentheses
  --> src/mdtest_snippet.py:30:13
   |
30 |     x = int(((yield 1)))
   |             ^^^^^^^^^^^
help: Remove extraneous parentheses
   |
29 |     # snapshot: extraneous-parentheses
   -     x = int(((yield 1)))
30 +     x = int((yield 1))
31 |
   |
```

The same rewrite works in an indented call.

```py

if True:
    print(
        # snapshot: extraneous-parentheses
        ("foo{}".format(1))
    )
```

```snapshot
error[UP034]: Avoid extraneous parentheses
  --> src/mdtest_snippet.py:35:9
   |
35 |         ("foo{}".format(1))
   |         ^^^^^^^^^^^^^^^^^^^
help: Remove extraneous parentheses
   |
34 |         # snapshot: extraneous-parentheses
   -         ("foo{}".format(1))
35 +         "foo{}".format(1)
36 |     )
   |
```

A sole generator-expression argument does not need an extra pair of parentheses.

```py

# snapshot: extraneous-parentheses
print((x for x in range(3)))
```

```snapshot
error[UP034]: Avoid extraneous parentheses
  --> src/mdtest_snippet.py:39:7
   |
39 | print((x for x in range(3)))
   |       ^^^^^^^^^^^^^^^^^^^^^
help: Remove extraneous parentheses
   |
38 | # snapshot: extraneous-parentheses
   - print((x for x in range(3)))
39 + print(x for x in range(3))
40 |
   |
```

Tuple arguments, empty tuples, generator expressions alongside another argument, and required
`yield` parentheses are preserved.

```py

# OK
print("foo")

# OK
print((1, 2, 3))

# OK
print(())

# OK
print((1,))

# OK
sum((block.code for block in blocks), [])

# OK
def f():
    x = int((yield 1))

# OK
sum((i for i in range(3)), [])

```

<!-- fmt:on -->
