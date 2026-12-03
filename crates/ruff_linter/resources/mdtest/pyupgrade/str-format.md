# `str-format` (`UP032`)

```toml
lint.select = ["UP032"]
```

## Repeated arguments with side effects

A `str.format` argument is evaluated once, but an f-string re-evaluates it on every interpolation. So
when an argument is used more than once and can have a side effect, the call is left unconverted to
avoid running that side effect twice. This used to cover only call expressions; it now covers any
side-effecting expression, such as a subscript or a walrus binding. Even a builtin call like `list()`
counts, since the f-string would construct a new object on each interpolation.

```py
def foo(): ...


d = {}

"{x} {x}".format(x=foo())
"{x} {x}".format(x=d["k"])
"{x} {x}".format(x=(y := 1))
"{x.append} {x.append}".format(x=list())
```

## A single use is still converted

When the argument is interpolated once, the side effect runs once either way, so the fix is safe.

```py
def foo(): ...


"{x}".format(x=foo())  # snapshot: str-format
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:4:1
  |
4 | "{x}".format(x=foo())  # snapshot: str-format
  | ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
3 |
  - "{x}".format(x=foo())  # snapshot: str-format
4 + f"{foo()}"  # snapshot: str-format
  |
```

## A leading empty literal is preserved

An empty literal in an implicit string concatenation contributes nothing to the f-string, but
dropping a leading one would orphan whatever precedes the first kept segment, such as a stray space,
an opening parenthesis, or a comment. A leading empty literal is left in place instead.

```py
"" "{}".format(x)  # snapshot: str-format
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:1:1
  |
1 | "" "{}".format(x)  # snapshot: str-format
  | ^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
  - "" "{}".format(x)  # snapshot: str-format
1 + "" f"{x}"  # snapshot: str-format
2 | "a" "" "{}".format(x)  # snapshot: str-format
  |
```

```py
"a" "" "{}".format(x)  # snapshot: str-format
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:2:1
  |
2 | "a" "" "{}".format(x)  # snapshot: str-format
  | ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
1 | "" "{}".format(x)  # snapshot: str-format
  - "a" "" "{}".format(x)  # snapshot: str-format
2 + "a" f"{x}"  # snapshot: str-format
3 | x = ("" "{}").format(value)  # snapshot: str-format
  |
```

A leading empty literal inside parentheses must keep the opening parenthesis, otherwise the fix would
introduce a syntax error by leaving the closing one unbalanced.

```py
x = ("" "{}").format(value)  # snapshot: str-format
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:3:5
  |
3 | x = ("" "{}").format(value)  # snapshot: str-format
  |     ^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
2 | "a" "" "{}".format(x)  # snapshot: str-format
  - x = ("" "{}").format(value)  # snapshot: str-format
3 + x = ("" f"{value}")  # snapshot: str-format
4 | foo(
  |
```

A comment between a leading empty literal and the f-string must not be dropped by a safe fix.

```py
foo(
    ""  # snapshot: str-format
    # comment
    "{}".format(value)
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:5:5
  |
5 | /     ""  # snapshot: str-format
6 | |     # comment
7 | |     "{}".format(value)
  | |______________________^
help: Convert to f-string
  |
6 |     # comment
  -     "{}".format(value)
7 +     f"{value}"
8 | )
  |
```

When every segment is an empty literal, the leading one is still preserved, keeping the concatenation
and its parentheses balanced.

```py
y = ("" "").format(value)  # snapshot: str-format
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:9:5
  |
9 | y = ("" "").format(value)  # snapshot: str-format
  |     ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
8 | )
  - y = ("" "").format(value)  # snapshot: str-format
9 + y = ("" "")  # snapshot: str-format
  |
```

## Format strings with no equivalent f-string are skipped

Some `str.format` calls parse fine but have no f-string that behaves the same, so UP032 leaves them
alone.

A signed name such as `+0` is a keyword, not a positional index, so the call raises `KeyError`.
There is no keyword argument to interpolate, so the call is skipped:

```py
"{+0}".format(0)
"{-0}".format(0)
```

A non-identifier attribute is `getattr(x, " a")`, whereas `f"{x. a}"` reads `x.a`:

```py
"{. a}".format(x)
```

A string key that contains the quote the f-string would wrap it in:

```py
"{[']}".format(x)
```

A string key containing a backslash. `str.format` takes the key literally, but quoted inside a
replacement field it becomes a regular string literal, where a backslash starts an escape sequence in
a raw string or escapes the closing quote at the end of the key:

```py
r"{[\n]}".format(x)
"{[\]}".format(x)
```

A conversion other than `s`, `r`, or `a` raises `ValueError`:

```py
"{!?}".format(0)
```

Mixing automatic and manual field numbering also raises `ValueError`:

```py
"{} {1}".format(x, y)
"{0} {}".format(x, y)
```

## A signed element index is a string key

Inside brackets, `str.format` only reads an all-digit index as an integer. A signed one is a string
key, so it converts to a quoted subscript rather than an integer one:

```py
"{0[+1]}".format(d)  # snapshot: str-format
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:1:1
  |
1 | "{0[+1]}".format(d)  # snapshot: str-format
  | ^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
  - "{0[+1]}".format(d)  # snapshot: str-format
1 + f"{d['+1']}"  # snapshot: str-format
  |
```

## Valid conversions are unaffected

```py
"{!r}".format(x)  # snapshot: str-format
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:1:1
  |
1 | "{!r}".format(x)  # snapshot: str-format
  | ^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
  - "{!r}".format(x)  # snapshot: str-format
1 + f"{x!r}"  # snapshot: str-format
  |
```

## Format conversion forms

```toml
target-version = "py315"
lint.select = ["UP032"]
```

<!-- fmt:off -->

Positional fields become interpolations in their original order. Explicit indices and named fields
can change the interpolation order.

```py

# snapshot: str-format
"{} {}".format(a, b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:3:1
  |
3 | "{} {}".format(a, b)
  | ^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
2 | # snapshot: str-format
  - "{} {}".format(a, b)
3 + f"{a} {b}"
4 |
  |
```

```py

# snapshot: str-format
"{1} {0}".format(a, b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:6:1
  |
6 | "{1} {0}".format(a, b)
  | ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
5 | # snapshot: str-format
  - "{1} {0}".format(a, b)
6 + f"{b} {a}"
7 |
  |
```

```py

# snapshot: str-format
"{0} {1} {0}".format(a, b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:9:1
  |
9 | "{0} {1} {0}".format(a, b)
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
8  | # snapshot: str-format
   - "{0} {1} {0}".format(a, b)
9  + f"{a} {b} {a}"
10 |
   |
```

Attribute and subscript fields keep their access paths.

```py

# snapshot: str-format
"{x.y}".format(x=z)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:12:1
   |
12 | "{x.y}".format(x=z)
   | ^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
11 | # snapshot: str-format
   - "{x.y}".format(x=z)
12 + f"{z.y}"
13 |
   |
```

```py

# snapshot: str-format
"{x} {y} {x}".format(x=a, y=b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:15:1
   |
15 | "{x} {y} {x}".format(x=a, y=b)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
14 | # snapshot: str-format
   - "{x} {y} {x}".format(x=a, y=b)
15 + f"{a} {b} {a}"
16 |
   |
```

```py

# snapshot: str-format
"{.x} {.y}".format(a, b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:18:1
   |
18 | "{.x} {.y}".format(a, b)
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
17 | # snapshot: str-format
   - "{.x} {.y}".format(a, b)
18 + f"{a.x} {b.y}"
19 |
   |
```

Calls and other expressions can be interpolated directly.

```py

# snapshot: str-format
"{} {}".format(a.b, c.d)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:21:1
   |
21 | "{} {}".format(a.b, c.d)
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
20 | # snapshot: str-format
   - "{} {}".format(a.b, c.d)
21 + f"{a.b} {c.d}"
22 |
   |
```

```py

# snapshot: str-format
"{}".format(a())
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:24:1
   |
24 | "{}".format(a())
   | ^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
23 | # snapshot: str-format
   - "{}".format(a())
24 + f"{a()}"
25 |
   |
```

```py

# snapshot: str-format
"{}".format(a.b())
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:27:1
   |
27 | "{}".format(a.b())
   | ^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
26 | # snapshot: str-format
   - "{}".format(a.b())
27 + f"{a.b()}"
28 |
   |
```

```py

# error: 1 [str-format] "Use f-string instead of `format` call"
"{}".format(a.b().c())
```

```py

# snapshot: str-format
"hello {}!".format(name)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:33:1
   |
33 | "hello {}!".format(name)
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
32 | # snapshot: str-format
   - "hello {}!".format(name)
33 + f"hello {name}!"
34 |
   |
```

```py

# snapshot: str-format
"{}{b}{}".format(a, c, b=b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:36:1
   |
36 | "{}{b}{}".format(a, c, b=b)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
35 | # snapshot: str-format
   - "{}{b}{}".format(a, c, b=b)
36 + f"{a}{b}{c}"
37 |
   |
```

Literal spelling and quote style are preserved where needed.

```py

# snapshot: str-format
"{}".format(0x0)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:39:1
   |
39 | "{}".format(0x0)
   | ^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
38 | # snapshot: str-format
   - "{}".format(0x0)
39 + f"{0x0}"
40 |
   |
```

```py

# snapshot: str-format
"""{} {}""".format(a, b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:42:1
   |
42 | """{} {}""".format(a, b)
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
41 | # snapshot: str-format
   - """{} {}""".format(a, b)
42 + f"""{a} {b}"""
43 |
   |
```

```py

# snapshot: str-format
"foo{}".format(1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:45:1
   |
45 | "foo{}".format(1)
   | ^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
44 | # snapshot: str-format
   - "foo{}".format(1)
45 + f"foo{1}"
46 |
   |
```

```py

# snapshot: str-format
r"foo{}".format(1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:48:1
   |
48 | r"foo{}".format(1)
   | ^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
47 | # snapshot: str-format
   - r"foo{}".format(1)
48 + rf"foo{1}"
49 |
   |
```

A format call can appear in an assignment or another call.

```py

# snapshot: str-format
x = "{a}".format(a=1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:51:5
   |
51 | x = "{a}".format(a=1)
   |     ^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
50 | # snapshot: str-format
   - x = "{a}".format(a=1)
51 + x = f"{1}"
52 |
   |
```

```py

# snapshot: str-format
print("foo {} ".format(x))
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:54:7
   |
54 | print("foo {} ".format(x))
   |       ^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
53 | # snapshot: str-format
   - print("foo {} ".format(x))
54 + print(f"foo {x} ")
55 |
   |
```

Nested attributes and subscripts remain part of the interpolation.

```py

# snapshot: str-format
"{a[b]}".format(a=a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:57:1
   |
57 | "{a[b]}".format(a=a)
   | ^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
56 | # snapshot: str-format
   - "{a[b]}".format(a=a)
57 + f"{a['b']}"
58 |
   |
```

```py

# snapshot: str-format
"{a.a[b]}".format(a=a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:60:1
   |
60 | "{a.a[b]}".format(a=a)
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
59 | # snapshot: str-format
   - "{a.a[b]}".format(a=a)
60 + f"{a.a['b']}"
61 |
   |
```

Escaped braces stay literal.

```py

# snapshot: str-format
"{}{{}}{}".format(escaped, y)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:63:1
   |
63 | "{}{{}}{}".format(escaped, y)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
62 | # snapshot: str-format
   - "{}{{}}{}".format(escaped, y)
63 + f"{escaped}{{}}{y}"
64 |
   |
```

```py

# snapshot: str-format
"{}".format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:66:1
   |
66 | "{}".format(a)
   | ^^^^^^^^^^^^^^
help: Convert to f-string
   |
65 | # snapshot: str-format
   - "{}".format(a)
66 + f"{a}"
67 |
   |
```

```py

# snapshot: str-format
'({}={{0!e}})'.format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:69:1
   |
69 | '({}={{0!e}})'.format(a)
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
68 | # snapshot: str-format
   - '({}={{0!e}})'.format(a)
69 + f'({a}={{0!e}})'
70 |
   |
```

Field conversion works with each of the supported quote styles.

```py

# snapshot: str-format
"{[b]}".format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:72:1
   |
72 | "{[b]}".format(a)
   | ^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
71 | # snapshot: str-format
   - "{[b]}".format(a)
72 + f"{a['b']}"
73 |
   |
```

```py

# snapshot: str-format
'{[b]}'.format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:75:1
   |
75 | '{[b]}'.format(a)
   | ^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
74 | # snapshot: str-format
   - '{[b]}'.format(a)
75 + f'{a["b"]}'
76 |
   |
```

```py

# snapshot: str-format
"""{[b]}""".format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:78:1
   |
78 | """{[b]}""".format(a)
   | ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
77 | # snapshot: str-format
   - """{[b]}""".format(a)
78 + f"""{a["b"]}"""
79 |
   |
```

```py

# snapshot: str-format
'''{[b]}'''.format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:81:1
   |
81 | '''{[b]}'''.format(a)
   | ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
80 | # snapshot: str-format
   - '''{[b]}'''.format(a)
81 + f'''{a["b"]}'''
82 |
   |
```

Multiline calls and triple-quoted strings retain their required layout.

```py

# snapshot: str-format
"{}".format(
    1
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:84:1
   |
84 | / "{}".format(
85 | |     1
86 | | )
   | |_^
help: Convert to f-string
   |
83 | # snapshot: str-format
   - "{}".format(
   -     1
   - )
84 + f"{1}"
85 |
   |
```

```py

# snapshot: str-format
"123456789 {}".format(
    1111111111111111111111111111111111111111111111111111111111111111111111111,
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:89:1
   |
89 | / "123456789 {}".format(
90 | |     1111111111111111111111111111111111111111111111111111111111111111111111111,
91 | | )
   | |_^
help: Convert to f-string
   |
88 | # snapshot: str-format
   - "123456789 {}".format(
   -     1111111111111111111111111111111111111111111111111111111111111111111111111,
   - )
89 + f"123456789 {1111111111111111111111111111111111111111111111111111111111111111111111111}"
90 |
   |
```

```py

# snapshot: str-format
"""
{}
""".format(1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:94:1
   |
94 | / """
95 | | {}
96 | | """.format(1)
   | |_____________^
help: Convert to f-string
   |
93 | # snapshot: str-format
94 + f"""
95 + {1}
96 | """
   - {}
   - """.format(1)
97 |
   |
```

```py

# snapshot: str-format
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = """
{}
""".format(
    111111
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:99:85
    |
 99 |   aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = """
    |  _____________________________________________________________________________________^
100 | | {}
101 | | """.format(
102 | |     111111
103 | | )
    | |_^
help: Convert to f-string
    |
98  | # snapshot: str-format
    - aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = """
    - {}
    - """.format(
    -     111111
    - )
99  + aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = f"""
100 + {111111}
101 + """
102 |
    |
```

Implicitly concatenated literals are converted without losing intervening comments or empty
segments.

```py

# snapshot: str-format
"{a}" "{b}".format(a=1, b=1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:106:1
    |
106 | "{a}" "{b}".format(a=1, b=1)
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
105 | # snapshot: str-format
    - "{a}" "{b}".format(a=1, b=1)
106 + f"{1}" f"{1}"
107 |
    |
```

```py

# snapshot: str-format
(
    "{a}"
    "{b}"
).format(a=1, b=1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:109:1
    |
109 | / (
110 | |     "{a}"
111 | |     "{b}"
112 | | ).format(a=1, b=1)
    | |__________________^
help: Convert to f-string
    |
109 | (
    -     "{a}"
    -     "{b}"
    - ).format(a=1, b=1)
110 +     f"{1}"
111 +     f"{1}"
112 + )
113 |
    |
```

```py

# snapshot: str-format
(
    "{a}"
    ""
    "{b}"
    ""
).format(a=1, b=1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:115:1
    |
115 | / (
116 | |     "{a}"
117 | |     ""
118 | |     "{b}"
119 | |     ""
120 | | ).format(a=1, b=1)
    | |__________________^
help: Convert to f-string
    |
115 | (
    -     "{a}"
    -     ""
    -     "{b}"
    -     ""
    - ).format(a=1, b=1)
116 +     f"{1}"
117 +     f"{1}"
118 + )
119 |
    |
```

```py

(
    # snapshot: str-format
    (
        # comment
        "{a}"
        # comment
        "{b}"
    )
    # comment
    .format(a=1, b=1)
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:124:5
    |
124 | /     (
125 | |         # comment
126 | |         "{a}"
127 | |         # comment
128 | |         "{b}"
129 | |     )
130 | |     # comment
131 | |     .format(a=1, b=1)
    | |_____________________^
help: Convert to f-string
    |
125 |         # comment
    -         "{a}"
126 +         f"{1}"
127 |         # comment
    -         "{b}"
128 +         f"{1}"
129 |     )
130 |     # comment
    -     .format(a=1, b=1)
131 +     
132 | )
    |
```

```py

# snapshot: str-format
(
    "{a}"
    "b"
).format(a=1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:135:1
    |
135 | / (
136 | |     "{a}"
137 | |     "b"
138 | | ).format(a=1)
    | |_____________^
help: Convert to f-string
    |
135 | (
    -     "{a}"
136 +     f"{1}"
137 |     "b"
    - ).format(a=1)
138 + )
139 |
    |
```

The replacement inserts whitespace when it would otherwise join a preceding keyword.

```py


def d(osname, version, release):
    # snapshot: str-format
    return"{}-{}.{}".format(osname, version, release)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:143:11
    |
143 |     return"{}-{}.{}".format(osname, version, release)
    |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
142 |     # snapshot: str-format
    -     return"{}-{}.{}".format(osname, version, release)
143 +     return f"{osname}-{version}.{release}"
144 |
    |
```

```py


def e():
    # error: 10 [str-format] "Use f-string instead of `format` call"
    yield"{}".format(1)
```

```py


# error: 7 [str-format] "Use f-string instead of `format` call"
assert"{}".format(1)
```

Awaited expressions can be interpolated in asynchronous functions.

```py


async def c():
    # snapshot: str-format
    return "{}".format(await 3)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:157:12
    |
157 |     return "{}".format(await 3)
    |            ^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
156 |     # snapshot: str-format
    -     return "{}".format(await 3)
157 +     return f"{await 3}"
158 |
    |
```

```py


async def c():
    # snapshot: str-format
    return "{}".format(1 + await 3)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:162:12
    |
162 |     return "{}".format(1 + await 3)
    |            ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
161 |     # snapshot: str-format
    -     return "{}".format(1 + await 3)
162 +     return f"{1 + await 3}"
163 |
    |
```

Arithmetic expressions remain inside the interpolation.

```py


# snapshot: str-format
"{}".format(1 * 2)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:166:1
    |
166 | "{}".format(1 * 2)
    | ^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
165 | # snapshot: str-format
    - "{}".format(1 * 2)
166 + f"{1 * 2}"
167 |
    |
```

A Unicode character-name escape remains intact in the generated f-string.

```py

# snapshot: str-format
"\N{snowman} {}".format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:169:1
    |
169 | "\N{snowman} {}".format(a)
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
168 | # snapshot: str-format
    - "\N{snowman} {}".format(a)
169 + f"\N{snowman} {a}"
170 |
    |
```

Malformed fields, unmatched arguments, byte strings, and nested format specifications are not
converted.

```py

"{".format(a)
```

```py

"}".format(a)
```

```py

"{} {}".format(*a)
```

```py

"{x} {x}".format(arg)
```

```py

"{x.y} {x.z}".format(arg)
```

```py

b"{} {}".format(a, b)
```

```py

"{:{}}".format(x, y)
```

```py

"{}{}".format(a)
```

```py

"" "{}".format(a["\\"])
```

```py

"{}".format(a["b"])
```

```py

r'"\N{snowman} {}".format(a)'
```

Line length and multiline arguments can prevent a conversion.

```py

# snapshot: str-format
"123456789 {}".format(
    11111111111111111111111111111111111111111111111111111111111111111111111111,
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:194:1
    |
194 | / "123456789 {}".format(
195 | |     11111111111111111111111111111111111111111111111111111111111111111111111111,
196 | | )
    | |_^
help: Convert to f-string
    |
193 | # snapshot: str-format
    - "123456789 {}".format(
    -     11111111111111111111111111111111111111111111111111111111111111111111111111,
    - )
194 + f"123456789 {11111111111111111111111111111111111111111111111111111111111111111111111111}"
195 |
    |
```

```py

# snapshot: str-format
"""
{}
{}
{}
""".format(
1,
2,
111111111111111111111111111111111111111111111111111111111111111111111111111111111111111,
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:199:1
    |
199 | / """
200 | | {}
201 | | {}
202 | | {}
203 | | """.format(
204 | | 1,
205 | | 2,
206 | | 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111,
207 | | )
    | |_^
help: Convert to f-string
    |
198 | # snapshot: str-format
199 + f"""
200 + {1}
201 + {2}
202 + {111111111111111111111111111111111111111111111111111111111111111111111111111111111111111}
203 | """
    - {}
    - {}
    - {}
    - """.format(
    - 1,
    - 2,
    - 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111,
    - )
204 |
    |
```

```py

# snapshot: str-format
aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = """{}
""".format(
    111111
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:210:84
    |
210 |   aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = """{}
    |  ____________________________________________________________________________________^
211 | | """.format(
212 | |     111111
213 | | )
    | |_^
help: Convert to f-string
    |
209 | # snapshot: str-format
    - aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = """{}
    - """.format(
    -     111111
    - )
210 + aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa = f"""{111111}
211 + """
212 |
    |
```

```py

"{}".format(
    [
        1,
        2,
        3,
    ]
)
```

```py

"{a}".format(
    a=[
        1,
        2,
        3,
    ]
)
```

```py

(
    "{a}"
    "{1 + 2}"
).format(a=1)
```

```py

"{}".format(**c)
```

```py

# snapshot: str-format
"{}".format(
    1  # comment
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:239:1
    |
239 | / "{}".format(
240 | |     1  # comment
241 | | )
    | |_^
help: Convert to f-string
```

A replacement can exceed the configured line length when it remains shorter than the original
line.

```py


# The fixed string will exceed the line length, but it's still smaller than the
# existing line length, so it's fine.
# snapshot: str-format
"<Customer: {}, {}, {}, {}, {}>".format(self.internal_ids, self.external_ids, self.properties, self.tags, self.others)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:247:1
    |
247 | "<Customer: {}, {}, {}, {}, {}>".format(self.internal_ids, self.external_ids, self.properties, self.tags, self.others)
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
246 | # snapshot: str-format
    - "<Customer: {}, {}, {}, {}, {}>".format(self.internal_ids, self.external_ids, self.properties, self.tags, self.others)
247 + f"<Customer: {self.internal_ids}, {self.external_ids}, {self.properties}, {self.tags}, {self.others}>"
248 |
    |
```

Trailing empty literal segments are removed while the surrounding exception call remains.

```py

# When fixing, trim the trailing empty string.
# snapshot: str-format
raise ValueError("Conflicting configuration dicts: {!r} {!r}"
                 "".format(new_dict, d))
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:251:18
    |
251 |   raise ValueError("Conflicting configuration dicts: {!r} {!r}"
    |  __________________^
252 | |                  "".format(new_dict, d))
    | |_______________________________________^
help: Convert to f-string
    |
250 | # snapshot: str-format
    - raise ValueError("Conflicting configuration dicts: {!r} {!r}"
    -                  "".format(new_dict, d))
251 + raise ValueError(f"Conflicting configuration dicts: {new_dict!r} {d!r}")
252 |
    |
```

```py

# When fixing, trim the trailing empty string.
# snapshot: str-format
raise ValueError("Conflicting configuration dicts: {!r} {!r}"
                 .format(new_dict, d))
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:256:18
    |
256 |   raise ValueError("Conflicting configuration dicts: {!r} {!r}"
    |  __________________^
257 | |                  .format(new_dict, d))
    | |_____________________________________^
help: Convert to f-string
    |
255 | # snapshot: str-format
    - raise ValueError("Conflicting configuration dicts: {!r} {!r}"
    -                  .format(new_dict, d))
256 + raise ValueError(f"Conflicting configuration dicts: {new_dict!r} {d!r}"
257 +                  )
258 |
    |
```

```py

raise ValueError(
    # snapshot: str-format
    "Conflicting configuration dicts: {!r} {!r}"
    "".format(new_dict, d)
)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:261:5
    |
261 | /     "Conflicting configuration dicts: {!r} {!r}"
262 | |     "".format(new_dict, d)
    | |__________________________^
help: Convert to f-string
    |
260 |     # snapshot: str-format
    -     "Conflicting configuration dicts: {!r} {!r}"
    -     "".format(new_dict, d)
261 +     f"Conflicting configuration dicts: {new_dict!r} {d!r}"
262 | )
    |
```

```py

raise ValueError(
    # snapshot: str-format
    "Conflicting configuration dicts: {!r} {!r}"
    "".format(new_dict, d)

)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:267:5
    |
267 | /     "Conflicting configuration dicts: {!r} {!r}"
268 | |     "".format(new_dict, d)
    | |__________________________^
help: Convert to f-string
    |
266 |     # snapshot: str-format
    -     "Conflicting configuration dicts: {!r} {!r}"
    -     "".format(new_dict, d)
267 +     f"Conflicting configuration dicts: {new_dict!r} {d!r}"
268 |
    |
```

Literal braces in neighboring concatenated strings are unescaped or retained as appropriate.

```py

# The first string will be converted to an f-string and the curly braces in the second should be converted to be unescaped
# snapshot: str-format
(
    "{}"
    "{{}}"
).format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:274:1
    |
274 | / (
275 | |     "{}"
276 | |     "{{}}"
277 | | ).format(a)
    | |___________^
help: Convert to f-string
    |
274 | (
275 +     f"{a}"
276 |     "{}"
    -     "{{}}"
    - ).format(a)
277 + )
278 |
    |
```

```py

# snapshot: str-format
("{}" "{{}}").format(a)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:280:1
    |
280 | ("{}" "{{}}").format(a)
    | ^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
279 | # snapshot: str-format
    - ("{}" "{{}}").format(a)
280 + (f"{a}" "{}")
281 |
    |
```

```py


# Both strings will be converted to an f-string and the curly braces in the second should left escaped
# snapshot: str-format
(
    "{}"
    "{{{}}}"
).format(a, b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:285:1
    |
285 | / (
286 | |     "{}"
287 | |     "{{{}}}"
288 | | ).format(a, b)
    | |______________^
help: Convert to f-string
    |
285 | (
    -     "{}"
    -     "{{{}}}"
    - ).format(a, b)
286 +     f"{a}"
287 +     f"{{{b}}}"
288 + )
289 |
    |
```

```py

# snapshot: str-format
("{}" "{{{}}}").format(a, b)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:291:1
    |
291 | ("{}" "{{{}}}").format(a, b)
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
290 | # snapshot: str-format
    - ("{}" "{{{}}}").format(a, b)
291 + (f"{a}" f"{{{b}}}")
292 |
    |
```

Dictionary expressions are parenthesized when necessary inside an interpolation.

```py

# The dictionary should be parenthesized.
# snapshot: str-format
"{}".format({0: 1}[0])
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:295:1
    |
295 | "{}".format({0: 1}[0])
    | ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
294 | # snapshot: str-format
    - "{}".format({0: 1}[0])
295 + f"{({0: 1}[0])}"
296 |
    |
```

```py

# The dictionary should be parenthesized.
# snapshot: str-format
"{}".format({0: 1}.bar)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:299:1
    |
299 | "{}".format({0: 1}.bar)
    | ^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
298 | # snapshot: str-format
    - "{}".format({0: 1}.bar)
299 + f"{({0: 1}.bar)}"
300 |
    |
```

```py

# The dictionary should be parenthesized.
# snapshot: str-format
"{}".format({0: 1}())
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:303:1
    |
303 | "{}".format({0: 1}())
    | ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
302 | # snapshot: str-format
    - "{}".format({0: 1}())
303 + f"{({0: 1}())}"
304 |
    |
```

A repeated side-effecting argument is left unchanged. Distinct calls already present in separate
arguments can be interpolated.

```py

# The string shouldn't be converted, since it would require repeating the function call.
"{x} {x}".format(x=foo())
```

```py
"{0} {0}".format(foo())
```

```py

# The string _should_ be converted, since the function call is repeated in the arguments.
# snapshot: str-format
"{0} {1}".format(foo(), foo())
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:311:1
    |
311 | "{0} {1}".format(foo(), foo())
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
310 | # snapshot: str-format
    - "{0} {1}".format(foo(), foo())
311 + f"{foo()} {foo()}"
312 |
    |
```

A call with an empty format string can be removed while leaving the empty literal.

```py

# The call should be removed, but the string itself should remain.
# snapshot: str-format
''.format(self.project)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:315:1
    |
315 | ''.format(self.project)
    | ^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
314 | # snapshot: str-format
    - ''.format(self.project)
315 + ''
316 |
    |
```

```py

# The call should be removed, but the string itself should remain.
# error: 1 [str-format] "Use f-string instead of `format` call"
"".format(self.project)
```

Quoted annotations containing invalid-looking format calls do not crash the rule.

```py

# Not a valid type annotation but this test shouldn't result in a panic.
# Refer: https://github.com/astral-sh/ruff/issues/11736
# snapshot: str-format
x: "'{} + {}'.format(x, y)"
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:324:5
    |
324 | x: "'{} + {}'.format(x, y)"
    |     ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
323 | # snapshot: str-format
    - x: "'{} + {}'.format(x, y)"
324 + x: "f'{x} + {y}'"
325 |
    |
```

A named expression is parenthesized inside the interpolation.

```py

# Regression https://github.com/astral-sh/ruff/issues/21000
# Fix should parenthesize walrus
if __name__ == "__main__":
    number = 0
    # snapshot: str-format
    string = "{}".format(number := number + 1)
    print(string)

```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:331:14
    |
331 |     string = "{}".format(number := number + 1)
    |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
330 |     # snapshot: str-format
    -     string = "{}".format(number := number + 1)
331 +     string = f"{(number := number + 1)}"
332 |     print(string)
    |
```

Named character escapes are also preserved in ordinary and raw format strings. In a raw string,
Ruff interprets braces in the literal `\N{...}` text as format fields.

```py

# Unicode escape
# snapshot: str-format
"\N{angle}AOB = {angle}°".format(angle=180)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:337:1
    |
337 | "\N{angle}AOB = {angle}°".format(angle=180)
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
336 | # snapshot: str-format
    - "\N{angle}AOB = {angle}°".format(angle=180)
337 + f"\N{angle}AOB = {180}°"
338 |
    |
```

```py

# Raw string with \N{...}
# snapshot: str-format
r"\N{angle}AOB = {angle}°".format(angle=180)

```

```snapshot
error[UP032]: Use f-string instead of `format` call
   --> src/mdtest_snippet.py:341:1
    |
341 | r"\N{angle}AOB = {angle}°".format(angle=180)
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
    |
340 | # snapshot: str-format
    - r"\N{angle}AOB = {angle}°".format(angle=180)
341 + rf"\N{180}AOB = {180}°"
    |
```

<!-- fmt:on -->

## Format call at byte zero

```toml
target-version = "py315"
lint.select = ["UP032"]
```

<!-- fmt:off -->

The call can begin at byte zero. Ruff still produces the same safe replacement without requiring
preceding source text.

`UP032_1.py`:

```py
"{} {}".format(a, b)  # snapshot: str-format

```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/UP032_1.py:1:1
  |
1 | "{} {}".format(a, b)  # snapshot: str-format
  | ^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
  - "{} {}".format(a, b)  # snapshot: str-format
1 + f"{a} {b}"  # snapshot: str-format
  |
```

<!-- fmt:on -->

## Attribute fields and argument expressions

```toml
target-version = "py315"
lint.select = ["UP032"]
```

<!-- fmt:off -->

Attribute fields on decimal integers, floating-point literals, complex literals, and binary
literals retain the access.

```py
# snapshot: str-format
"{.real}".format(1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:2:1
  |
2 | "{.real}".format(1)
  | ^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
1 | # snapshot: str-format
  - "{.real}".format(1)
2 + f"{(1).real}"
3 | # snapshot: str-format
  |
```

```py
# snapshot: str-format
"{0.real}".format(1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:4:1
  |
4 | "{0.real}".format(1)
  | ^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
3 | # snapshot: str-format
  - "{0.real}".format(1)
4 + f"{(1).real}"
5 | # snapshot: str-format
  |
```

```py
# snapshot: str-format
"{a.real}".format(a=1)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:6:1
  |
6 | "{a.real}".format(a=1)
  | ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
  |
5 | # snapshot: str-format
  - "{a.real}".format(a=1)
6 + f"{(1).real}"
7 |
  |
```

```py

# snapshot: str-format
"{.real}".format(1.0)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
 --> src/mdtest_snippet.py:9:1
  |
9 | "{.real}".format(1.0)
  | ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
8  | # snapshot: str-format
   - "{.real}".format(1.0)
9  + f"{1.0.real}"
10 | # error: 1 [str-format] "Use f-string instead of `format` call"
   |
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{0.real}".format(1.0)
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{a.real}".format(a=1.0)
```

```py

# snapshot: str-format
"{.real}".format(1j)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:16:1
   |
16 | "{.real}".format(1j)
   | ^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
15 | # snapshot: str-format
   - "{.real}".format(1j)
16 + f"{1j.real}"
17 | # error: 1 [str-format] "Use f-string instead of `format` call"
   |
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{0.real}".format(1j)
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{a.real}".format(a=1j)
```

```py

# snapshot: str-format
"{.real}".format(0b01)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:23:1
   |
23 | "{.real}".format(0b01)
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
22 | # snapshot: str-format
   - "{.real}".format(0b01)
23 + f"{0b01.real}"
24 | # error: 1 [str-format] "Use f-string instead of `format` call"
   |
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{0.real}".format(0b01)
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{a.real}".format(a=0b01)
```

Other expressions can be interpolated directly, with parentheses where required.

```py

# snapshot: str-format
"{}".format(1 + 2)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:30:1
   |
30 | "{}".format(1 + 2)
   | ^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
29 | # snapshot: str-format
   - "{}".format(1 + 2)
30 + f"{1 + 2}"
31 | # snapshot: str-format
   |
```

```py
# snapshot: str-format
"{}".format([1, 2])
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:32:1
   |
32 | "{}".format([1, 2])
   | ^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
31 | # snapshot: str-format
   - "{}".format([1, 2])
32 + f"{[1, 2]}"
33 | # snapshot: str-format
   |
```

```py
# snapshot: str-format
"{}".format({1, 2})
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:34:1
   |
34 | "{}".format({1, 2})
   | ^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
33 | # snapshot: str-format
   - "{}".format({1, 2})
34 + f"{({1, 2})}"
35 | # snapshot: str-format
   |
```

```py
# snapshot: str-format
"{}".format({1: 2, 3: 4})
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:36:1
   |
36 | "{}".format({1: 2, 3: 4})
   | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
35 | # snapshot: str-format
   - "{}".format({1: 2, 3: 4})
36 + f"{({1: 2, 3: 4})}"
37 | # snapshot: str-format
   |
```

```py
# snapshot: str-format
"{}".format((i for i in range(2)))
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:38:1
   |
38 | "{}".format((i for i in range(2)))
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
37 | # snapshot: str-format
   - "{}".format((i for i in range(2)))
38 + f"{(i for i in range(2))}"
39 |
   |
```

The same expression forms can be used as the receiver of an attribute field.

```py

# snapshot: str-format
"{.real}".format(1 + 2)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:41:1
   |
41 | "{.real}".format(1 + 2)
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
40 | # snapshot: str-format
   - "{.real}".format(1 + 2)
41 + f"{(1 + 2).real}"
42 | # snapshot: str-format
   |
```

```py
# snapshot: str-format
"{.real}".format([1, 2])
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:43:1
   |
43 | "{.real}".format([1, 2])
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
42 | # snapshot: str-format
   - "{.real}".format([1, 2])
43 + f"{[1, 2].real}"
44 | # snapshot: str-format
   |
```

```py
# snapshot: str-format
"{.real}".format({1, 2})
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:45:1
   |
45 | "{.real}".format({1, 2})
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
44 | # snapshot: str-format
   - "{.real}".format({1, 2})
45 + f"{({1, 2}).real}"
46 | # snapshot: str-format
   |
```

```py
# snapshot: str-format
"{.real}".format({1: 2, 3: 4})
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:47:1
   |
47 | "{.real}".format({1: 2, 3: 4})
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
46 | # snapshot: str-format
   - "{.real}".format({1: 2, 3: 4})
47 + f"{({1: 2, 3: 4}).real}"
48 |
   |
```

Underscores in numeric literals are preserved.

```py

# https://github.com/astral-sh/ruff/issues/21017
# snapshot: str-format
"{.real}".format(1_2)
```

```snapshot
error[UP032]: Use f-string instead of `format` call
  --> src/mdtest_snippet.py:51:1
   |
51 | "{.real}".format(1_2)
   | ^^^^^^^^^^^^^^^^^^^^^
help: Convert to f-string
   |
50 | # snapshot: str-format
   - "{.real}".format(1_2)
51 + f"{(1_2).real}"
52 | # error: 1 [str-format] "Use f-string instead of `format` call"
   |
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{0.real}".format(1_2)
```

```py
# error: 1 [str-format] "Use f-string instead of `format` call"
"{a.real}".format(a=1_2)

```

<!-- fmt:on -->

## Multiline translation input

```toml
target-version = "py315"
lint.select = ["UP032"]
```

<!-- fmt:off -->

A multiline format call inside a translation function remains unchanged when conversion would
disrupt its layout.

```py
from django.utils.translation import gettext

long = 'long'
split_to = 'split_to'
gettext(
    'some super {} and complicated string so that the error code '
    'E501 Triggers when this is not {} multi-line'.format(
        long, split_to)
)

```

<!-- fmt:on -->
