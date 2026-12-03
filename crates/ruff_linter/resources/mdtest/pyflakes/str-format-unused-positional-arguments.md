# `str-format-unused-positional-arguments` (`F523`)

```toml
[lint]
select = ["F523"]
```

## Regression tests for [#15557]

These should both trigger the rule, but their fixes should not remove the `format` call. In the
first case, `format` will handle escaping `{{` to `{`, while in the second case, removing the
`format` call would suppress a `KeyError`:

```py
print("{{".format("!"))  # snapshot: str-format-unused-positional-arguments
print("{x}".format("!"))  # snapshot: str-format-unused-positional-arguments
```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 0
 --> src/mdtest_snippet.py:1:7
  |
1 | print("{{".format("!"))  # snapshot: str-format-unused-positional-arguments
  |       ^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0
  |
  - print("{{".format("!"))  # snapshot: str-format-unused-positional-arguments
1 + print("{{".format())  # snapshot: str-format-unused-positional-arguments
2 | print("{x}".format("!"))  # snapshot: str-format-unused-positional-arguments
  |


error[F523]: `.format` call has unused arguments at position(s): 0
 --> src/mdtest_snippet.py:2:7
  |
2 | print("{x}".format("!"))  # snapshot: str-format-unused-positional-arguments
  |       ^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0
  |
1 | print("{{".format("!"))  # snapshot: str-format-unused-positional-arguments
  - print("{x}".format("!"))  # snapshot: str-format-unused-positional-arguments
2 + print("{x}".format())  # snapshot: str-format-unused-positional-arguments
  |
```

## Positional format arguments

```toml
target-version = "py315"
lint.select = ["F523"]
```

<!-- fmt:off -->

Explicit field indexes and nested format specifications determine which positional arguments are
used. Not every unused-index pattern can be fixed safely.

```py
# snapshot: str-format-unused-positional-arguments
"{0}".format(1, 2)  # F523
# snapshot: str-format-unused-positional-arguments
"{1}".format(1, 2, 3)  # F523
"{1:{0}}".format(1, 2)  # No issues
# snapshot: str-format-unused-positional-arguments
"{1:{0}}".format(1, 2, 3)  # F523
# snapshot: str-format-unused-positional-arguments
"{0}{2}".format(1, 2)  # F523, # F524
# snapshot: str-format-unused-positional-arguments
"{1.arg[1]!r:0{2['arg']}{1}}".format(1, 2, 3, 4) # F523

```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 1
 --> src/mdtest_snippet.py:2:1
  |
2 | "{0}".format(1, 2)  # F523
  | ^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 1
  |
1 | # snapshot: str-format-unused-positional-arguments
  - "{0}".format(1, 2)  # F523
2 + "{0}".format(1, )  # F523
3 | # snapshot: str-format-unused-positional-arguments
  |


error[F523]: `.format` call has unused arguments at position(s): 0, 2
 --> src/mdtest_snippet.py:4:1
  |
4 | "{1}".format(1, 2, 3)  # F523
  | ^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0, 2


error[F523]: `.format` call has unused arguments at position(s): 2
 --> src/mdtest_snippet.py:7:1
  |
7 | "{1:{0}}".format(1, 2, 3)  # F523
  | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 2
  |
6 | # snapshot: str-format-unused-positional-arguments
  - "{1:{0}}".format(1, 2, 3)  # F523
7 + "{1:{0}}".format(1, 2, )  # F523
8 | # snapshot: str-format-unused-positional-arguments
  |


error[F523]: `.format` call has unused arguments at position(s): 1
 --> src/mdtest_snippet.py:9:1
  |
9 | "{0}{2}".format(1, 2)  # F523, # F524
  | ^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 1
   |
8  | # snapshot: str-format-unused-positional-arguments
   - "{0}{2}".format(1, 2)  # F523, # F524
9  + "{0}{2}".format(1, )  # F523, # F524
10 | # snapshot: str-format-unused-positional-arguments
   |


error[F523]: `.format` call has unused arguments at position(s): 0, 3
  --> src/mdtest_snippet.py:11:1
   |
11 | "{1.arg[1]!r:0{2['arg']}{1}}".format(1, 2, 3, 4) # F523
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0, 3
```

Implicit field numbers, including nested fields, also consume positional arguments.

```py
# snapshot: str-format-unused-positional-arguments
"{}".format(1, 2)  # F523
# snapshot: str-format-unused-positional-arguments
"{}".format(1, 2, 3)  # F523
"{:{}}".format(1, 2)  # No issues
# snapshot: str-format-unused-positional-arguments
"{:{}}".format(1, 2, 3)  # F523

```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 1
  --> src/mdtest_snippet.py:14:1
   |
14 | "{}".format(1, 2)  # F523
   | ^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 1
   |
13 | # snapshot: str-format-unused-positional-arguments
   - "{}".format(1, 2)  # F523
14 + "{}".format(1, )  # F523
15 | # snapshot: str-format-unused-positional-arguments
   |


error[F523]: `.format` call has unused arguments at position(s): 1, 2
  --> src/mdtest_snippet.py:16:1
   |
16 | "{}".format(1, 2, 3)  # F523
   | ^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 1, 2
   |
15 | # snapshot: str-format-unused-positional-arguments
   - "{}".format(1, 2, 3)  # F523
16 + "{}".format(1, )  # F523
17 | "{:{}}".format(1, 2)  # No issues
   |


error[F523]: `.format` call has unused arguments at position(s): 2
  --> src/mdtest_snippet.py:19:1
   |
19 | "{:{}}".format(1, 2, 3)  # F523
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 2
   |
18 | # snapshot: str-format-unused-positional-arguments
   - "{:{}}".format(1, 2, 3)  # F523
19 + "{:{}}".format(1, 2, )  # F523
20 |
   |
```

Ruff leaves unpacked arguments alone when their usage cannot be established, while reporting unused
explicit arguments.

```py
"{0}{1}".format(*args)  # No issues
"{0}{1}".format(1, *args)  # No issues
"{0}{1}".format(1, 2, *args)  # No issues
# snapshot: str-format-unused-positional-arguments
"{0}{1}".format(1, 2, 3, *args)  # F523

```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 2
  --> src/mdtest_snippet.py:25:1
   |
25 | "{0}{1}".format(1, 2, 3, *args)  # F523
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 2
```

Quoted characters inside the format string do not change which arguments are unused.

```py
# snapshot: str-format-unused-positional-arguments
"''1{0}".format(1, 2, 3)  # F523
# snapshot: str-format-unused-positional-arguments
'""{1}{0}'.format(1, 2, 3)  # F523

```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 1, 2
  --> src/mdtest_snippet.py:28:1
   |
28 | "''1{0}".format(1, 2, 3)  # F523
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 1, 2
   |
27 | # snapshot: str-format-unused-positional-arguments
   - "''1{0}".format(1, 2, 3)  # F523
28 + "''1{0}".format(1, )  # F523
29 | # snapshot: str-format-unused-positional-arguments
   |


error[F523]: `.format` call has unused arguments at position(s): 2
  --> src/mdtest_snippet.py:30:1
   |
30 | '""{1}{0}'.format(1, 2, 3)  # F523
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 2
   |
29 | # snapshot: str-format-unused-positional-arguments
   - '""{1}{0}'.format(1, 2, 3)  # F523
30 + '""{1}{0}'.format(1, 2, )  # F523
31 |
   |
```

Dropping an earlier positional argument could change the remaining field indexes, so those cases are
reported without a fix.

```py
# snapshot: str-format-unused-positional-arguments
"{1}{2}".format(1, 2, 3)  # F523, # F524
# snapshot: str-format-unused-positional-arguments
"{1}{3}".format(1, 2, 3, 4)  # F523, # F524
# snapshot: str-format-unused-positional-arguments
"{1} {8}".format(0, 1)  # F523, # F524

```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 0
  --> src/mdtest_snippet.py:33:1
   |
33 | "{1}{2}".format(1, 2, 3)  # F523, # F524
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0


error[F523]: `.format` call has unused arguments at position(s): 0, 2
  --> src/mdtest_snippet.py:35:1
   |
35 | "{1}{3}".format(1, 2, 3, 4)  # F523, # F524
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0, 2


error[F523]: `.format` call has unused arguments at position(s): 0
  --> src/mdtest_snippet.py:37:1
   |
37 | "{1} {8}".format(0, 1)  # F523, # F524
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0
```

The check preserves multiline call syntax and can remove a final argument while keeping keyword
arguments.

```py
# snapshot: str-format-unused-positional-arguments
(''
.format(2))

# snapshot: str-format-unused-positional-arguments
"Hello".format("world")
# snapshot: str-format-unused-positional-arguments
"Hello".format("world", key="value")

```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 0
  --> src/mdtest_snippet.py:40:2
   |
40 |   (''
   |  __^
41 | | .format(2))
   | |__________^
help: Remove unused positional arguments at position(s): 0
   |
39 | # snapshot: str-format-unused-positional-arguments
   - (''
   - .format(2))
40 + ('')
41 |
   |


error[F523]: `.format` call has unused arguments at position(s): 0
  --> src/mdtest_snippet.py:44:1
   |
44 | "Hello".format("world")
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0
   |
43 | # snapshot: str-format-unused-positional-arguments
   - "Hello".format("world")
44 + "Hello"
45 | # snapshot: str-format-unused-positional-arguments
   |


error[F523]: `.format` call has unused arguments at position(s): 0
  --> src/mdtest_snippet.py:46:1
   |
46 | "Hello".format("world", key="value")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 0
   |
45 | # snapshot: str-format-unused-positional-arguments
   - "Hello".format("world", key="value")
46 + "Hello".format(key="value")
47 |
   |
```

For <https://github.com/astral-sh/ruff/issues/18806>, dropping an unused argument with side effects
is unsafe; a side effect in an argument that remains does not make removal unsafe.

```py
# snapshot: str-format-unused-positional-arguments
"Hello, {0}".format("world", print(1))

# snapshot: str-format-unused-positional-arguments
"Hello, {0}".format(print(1), "Pikachu")

```

```snapshot
error[F523]: `.format` call has unused arguments at position(s): 1
  --> src/mdtest_snippet.py:49:1
   |
49 | "Hello, {0}".format("world", print(1))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 1
   |
48 | # snapshot: str-format-unused-positional-arguments
   - "Hello, {0}".format("world", print(1))
49 + "Hello, {0}".format("world", )
50 |
   |
note: This is an unsafe fix and may change runtime behavior


error[F523]: `.format` call has unused arguments at position(s): 1
  --> src/mdtest_snippet.py:52:1
   |
52 | "Hello, {0}".format(print(1), "Pikachu")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unused positional arguments at position(s): 1
   |
51 | # snapshot: str-format-unused-positional-arguments
   - "Hello, {0}".format(print(1), "Pikachu")
52 + "Hello, {0}".format(print(1), )
   |
```

<!-- fmt:on -->

[#15557]: https://github.com/astral-sh/ruff/issues/15557
