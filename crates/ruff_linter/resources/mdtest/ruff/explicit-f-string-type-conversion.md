# `explicit-f-string-type-conversion` (`RUF010`)

```toml
target-version = "py315"
lint.select = ["RUF010"]
```

## Conversion flags

<!-- fmt:off -->

The built-in `str`, `repr`, and `ascii` calls inside f-string interpolations can be replaced by
conversion flags.

```py
bla = b"bla"
d = {"a": b"bla", "b": b"bla", "c": b"bla"}


def foo(one_arg):
    pass


```

```py
# snapshot: explicit-f-string-type-conversion
# snapshot: explicit-f-string-type-conversion
# snapshot: explicit-f-string-type-conversion
f"{str(bla)}, {repr(bla)}, {ascii(bla)}"  # RUF010

```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:12:4
   |
12 | f"{str(bla)}, {repr(bla)}, {ascii(bla)}"  # RUF010
   |    ^^^^^^^^
help: Replace with conversion flag
   |
11 | # snapshot: explicit-f-string-type-conversion
   - f"{str(bla)}, {repr(bla)}, {ascii(bla)}"  # RUF010
12 + f"{bla!s}, {repr(bla)}, {ascii(bla)}"  # RUF010
13 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:12:16
   |
12 | f"{str(bla)}, {repr(bla)}, {ascii(bla)}"  # RUF010
   |                ^^^^^^^^^
help: Replace with conversion flag
   |
11 | # snapshot: explicit-f-string-type-conversion
   - f"{str(bla)}, {repr(bla)}, {ascii(bla)}"  # RUF010
12 + f"{str(bla)}, {bla!r}, {ascii(bla)}"  # RUF010
13 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:12:29
   |
12 | f"{str(bla)}, {repr(bla)}, {ascii(bla)}"  # RUF010
   |                             ^^^^^^^^^^
help: Replace with conversion flag
   |
11 | # snapshot: explicit-f-string-type-conversion
   - f"{str(bla)}, {repr(bla)}, {ascii(bla)}"  # RUF010
12 + f"{str(bla)}, {repr(bla)}, {bla!a}"  # RUF010
13 |
   |
```

The same conversions apply to values read from a dictionary.

```py
# snapshot: explicit-f-string-type-conversion
# error: 19 [explicit-f-string-type-conversion] "Use explicit conversion flag"
# error: 35 [explicit-f-string-type-conversion] "Use explicit conversion flag"
f"{str(d['a'])}, {repr(d['b'])}, {ascii(d['c'])}"  # RUF010

```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:17:4
   |
17 | f"{str(d['a'])}, {repr(d['b'])}, {ascii(d['c'])}"  # RUF010
   |    ^^^^^^^^^^^
help: Replace with conversion flag
   |
16 | # error: 35 [explicit-f-string-type-conversion] "Use explicit conversion flag"
   - f"{str(d['a'])}, {repr(d['b'])}, {ascii(d['c'])}"  # RUF010
17 + f"{d['a']!s}, {repr(d['b'])}, {ascii(d['c'])}"  # RUF010
18 |
   |
```

Extra parentheses are removed from the calls; an interpolation that already uses a conversion flag
is accepted.

```py
# snapshot: explicit-f-string-type-conversion
# error: 19 [explicit-f-string-type-conversion] "Use explicit conversion flag"
# error: 34 [explicit-f-string-type-conversion] "Use explicit conversion flag"
f"{(str(bla))}, {(repr(bla))}, {(ascii(bla))}"  # RUF010

# snapshot: explicit-f-string-type-conversion
# error: 29 [explicit-f-string-type-conversion] "Use explicit conversion flag"
f"{bla!s}, {(repr(bla))}, {(ascii(bla))}"  # RUF010
```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:22:5
   |
22 | f"{(str(bla))}, {(repr(bla))}, {(ascii(bla))}"  # RUF010
   |     ^^^^^^^^
help: Replace with conversion flag
   |
21 | # error: 34 [explicit-f-string-type-conversion] "Use explicit conversion flag"
   - f"{(str(bla))}, {(repr(bla))}, {(ascii(bla))}"  # RUF010
22 + f"{bla!s}, {(repr(bla))}, {(ascii(bla))}"  # RUF010
23 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:26:14
   |
26 | f"{bla!s}, {(repr(bla))}, {(ascii(bla))}"  # RUF010
   |              ^^^^^^^^^
help: Replace with conversion flag
   |
25 | # error: 29 [explicit-f-string-type-conversion] "Use explicit conversion flag"
   - f"{bla!s}, {(repr(bla))}, {(ascii(bla))}"  # RUF010
26 + f"{bla!s}, {bla!r}, {(ascii(bla))}"  # RUF010
27 |
   |
```

Other calls, `str` calls with encoding arguments, existing flags, ordinary strings, and a shadowed
`ascii` are accepted.

```py

f"{foo(bla)}"  # OK

f"{str(bla, 'ascii')}, {str(bla, encoding='cp1255')}"  # OK

f"{bla!s} {[]!r} {'bar'!a}"  # OK

"Not an f-string {str(bla)}, {repr(bla)}, {ascii(bla)}"  # OK


def ascii_shadowing():
    def ascii(arg):
        pass

    f"{ascii(bla)}"  # OK

```

An f-string joined with neighboring strings is checked without changing the surrounding text.

```py
(
    f"Member of tuple mismatches type at index {i}. Expected {of_shape_i}. Got "
    " intermediary content "
    # snapshot: explicit-f-string-type-conversion
    f" that flows {repr(obj)} of type {type(obj)}.{additional_message}"  # RUF010
)


```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:47:20
   |
47 |     f" that flows {repr(obj)} of type {type(obj)}.{additional_message}"  # RUF010
   |                    ^^^^^^^^^
help: Replace with conversion flag
   |
46 |     # snapshot: explicit-f-string-type-conversion
   -     f" that flows {repr(obj)} of type {type(obj)}.{additional_message}"  # RUF010
47 +     f" that flows {obj!r} of type {type(obj)}.{additional_message}"  # RUF010
48 | )
   |
```

Dictionary displays and dictionary-union expressions retain the parentheses needed inside an
f-string ([#16325](https://github.com/astral-sh/ruff/issues/16325)).

```py
# snapshot: explicit-f-string-type-conversion
f"{str({})}"

# snapshot: explicit-f-string-type-conversion
f"{str({} | {})}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:52:4
   |
52 | f"{str({})}"
   |    ^^^^^^^
help: Replace with conversion flag
   |
51 | # snapshot: explicit-f-string-type-conversion
   - f"{str({})}"
52 + f"{ {}!s}"
53 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:55:4
   |
55 | f"{str({} | {})}"
   |    ^^^^^^^^^^^^
help: Replace with conversion flag
   |
54 | # snapshot: explicit-f-string-type-conversion
   - f"{str({} | {})}"
55 + f"{ {} | {}!s}"
56 |
   |
```

The qualified `builtins.repr` call is recognized too.

```py
import builtins

# snapshot: explicit-f-string-type-conversion
f"{builtins.repr(1)}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:60:4
   |
60 | f"{builtins.repr(1)}"
   |    ^^^^^^^^^^^^^^^^
help: Replace with conversion flag
   |
59 | # snapshot: explicit-f-string-type-conversion
   - f"{builtins.repr(1)}"
60 + f"{1!r}"
61 |
   |
```

Lambda, assignment, keyword-argument, and generator expressions keep the grouping required by the
replacement.

```py

# snapshot: explicit-f-string-type-conversion
f"{repr(lambda: 1)}"

# snapshot: explicit-f-string-type-conversion
f"{repr(x := 2)}"

# snapshot: explicit-f-string-type-conversion
f"{str(object=3)}"

# snapshot: explicit-f-string-type-conversion
f"{str(x for x in [])}"

# snapshot: explicit-f-string-type-conversion
f"{str((x for x in []))}"
```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:64:4
   |
64 | f"{repr(lambda: 1)}"
   |    ^^^^^^^^^^^^^^^
help: Replace with conversion flag
   |
63 | # snapshot: explicit-f-string-type-conversion
   - f"{repr(lambda: 1)}"
64 + f"{(lambda: 1)!r}"
65 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:67:4
   |
67 | f"{repr(x := 2)}"
   |    ^^^^^^^^^^^^
help: Replace with conversion flag
   |
66 | # snapshot: explicit-f-string-type-conversion
   - f"{repr(x := 2)}"
67 + f"{(x := 2)!r}"
68 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:70:4
   |
70 | f"{str(object=3)}"
   |    ^^^^^^^^^^^^^
help: Replace with conversion flag
   |
69 | # snapshot: explicit-f-string-type-conversion
   - f"{str(object=3)}"
70 + f"{3!s}"
71 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:73:4
   |
73 | f"{str(x for x in [])}"
   |    ^^^^^^^^^^^^^^^^^^
help: Replace with conversion flag
   |
72 | # snapshot: explicit-f-string-type-conversion
   - f"{str(x for x in [])}"
73 + f"{(x for x in [])!s}"
74 |
   |


error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:76:4
   |
76 | f"{str((x for x in []))}"
   |    ^^^^^^^^^^^^^^^^^^^^
help: Replace with conversion flag
   |
75 | # snapshot: explicit-f-string-type-conversion
   - f"{str((x for x in []))}"
76 + f"{(x for x in [])!s}"
77 |
   |
```

Debug-text interpolations are accepted: changing their expression would also change the displayed
text.

```py

f"{str(1)=}"
f"{ascii(1)=}"
f"{repr(1)=}"
f"{str('hello')=}"
f"{ascii('hello')=}"
f"{repr('hello')=}"

```

Removing a comment inside the conversion call makes the fix unsafe
([#19745](https://github.com/astral-sh/ruff/issues/19745)).

```py
# snapshot: explicit-f-string-type-conversion
f"{ascii(
    # comment
    1
)}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
  --> src/mdtest_snippet.py:86:4
   |
86 |   f"{ascii(
   |  ____^
87 | |     # comment
88 | |     1
89 | | )}"
   | |_^
help: Replace with conversion flag
   |
85 | # snapshot: explicit-f-string-type-conversion
   - f"{ascii(
   -     # comment
   -     1
   - )}"
86 + f"{1!a}"
87 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# error: 4 [explicit-f-string-type-conversion] "Use explicit conversion flag"
f"{repr(
    # comment
    1
)}"

```

```py
# error: 4 [explicit-f-string-type-conversion] "Use explicit conversion flag"
f"{str(
    # comment
    1
)}"

```

Comments after the argument can also be removed by the unsafe fix.

```py
# snapshot: explicit-f-string-type-conversion
f"{ascii(1  # comment
)}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
   --> src/mdtest_snippet.py:104:4
    |
104 |   f"{ascii(1  # comment
    |  ____^
105 | | )}"
    | |_^
help: Replace with conversion flag
    |
103 | # snapshot: explicit-f-string-type-conversion
    - f"{ascii(1  # comment
    - )}"
104 + f"{1!a}"
105 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: explicit-f-string-type-conversion
f"{repr((
    1
)  # comment
)}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
   --> src/mdtest_snippet.py:108:4
    |
108 |   f"{repr((
    |  ____^
109 | |     1
110 | | )  # comment
111 | | )}"
    | |_^
help: Replace with conversion flag
    |
107 | # snapshot: explicit-f-string-type-conversion
    - f"{repr((
108 + f"{(
109 |     1
    - )  # comment
    - )}"
110 + )!r}"
111 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: explicit-f-string-type-conversion
f"{str((
    1
)
    # comment
)}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
   --> src/mdtest_snippet.py:114:4
    |
114 |   f"{str((
    |  ____^
115 | |     1
116 | | )
117 | |     # comment
118 | | )}"
    | |_^
help: Replace with conversion flag
    |
113 | # snapshot: explicit-f-string-type-conversion
    - f"{str((
114 + f"{(
115 |     1
    - )
    -     # comment
    - )}"
116 + )!s}"
117 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A comment preserved inside extra parentheses keeps the fix safe.

```py
# snapshot: explicit-f-string-type-conversion
f"{ascii((
    # comment
    1
))}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
   --> src/mdtest_snippet.py:121:4
    |
121 |   f"{ascii((
    |  ____^
122 | |     # comment
123 | |     1
124 | | ))}"
    | |__^
help: Replace with conversion flag
    |
120 | # snapshot: explicit-f-string-type-conversion
    - f"{ascii((
121 + f"{(
122 |     # comment
123 |     1
    - ))}"
124 + )!a}"
125 |
    |
```

```py
# snapshot: explicit-f-string-type-conversion
f"{repr((
    1  # comment
))}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
   --> src/mdtest_snippet.py:127:4
    |
127 |   f"{repr((
    |  ____^
128 | |     1  # comment
129 | | ))}"
    | |__^
help: Replace with conversion flag
    |
126 | # snapshot: explicit-f-string-type-conversion
    - f"{repr((
127 + f"{(
128 |     1  # comment
    - ))}"
129 + )!r}"
130 |
    |
```

```py
# snapshot: explicit-f-string-type-conversion
f"{repr((
    1
    # comment
))}"

```

```snapshot
error[RUF010]: Use explicit conversion flag
   --> src/mdtest_snippet.py:132:4
    |
132 |   f"{repr((
    |  ____^
133 | |     1
134 | |     # comment
135 | | ))}"
    | |__^
help: Replace with conversion flag
    |
131 | # snapshot: explicit-f-string-type-conversion
    - f"{repr((
132 + f"{(
133 |     1
134 |     # comment
    - ))}"
135 + )!r}"
136 |
    |
```

```py
# error: 4 [explicit-f-string-type-conversion] "Use explicit conversion flag"
f"{repr((
    # comment
    1
))}"

```

```py
# error: 4 [explicit-f-string-type-conversion] "Use explicit conversion flag"
f"{str((
    # comment
    1
))}"

```

<!-- fmt:on -->
