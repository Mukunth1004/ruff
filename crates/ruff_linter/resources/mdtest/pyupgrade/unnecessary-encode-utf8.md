# `unnecessary-encode-utf8` (`UP012`)

```toml
target-version = "py315"
lint.select = ["UP012"]
```

## UTF-8 encoding of literals

<!-- fmt:off -->

For ASCII literals, Ruff replaces a UTF-8 `encode` call with a bytes literal. Equivalent UTF-8
spellings and the default encoding produce the same result; these fixes are safe.

```py
# snapshot: unnecessary-encode-utf8
"foo".encode("utf-8")  # b"foo"
# snapshot: unnecessary-encode-utf8
"foo".encode("u8")  # b"foo"
# snapshot: unnecessary-encode-utf8
"foo".encode()  # b"foo"
# snapshot: unnecessary-encode-utf8
"foo".encode("UTF8")  # b"foo"
# snapshot: unnecessary-encode-utf8
U"foo".encode("utf-8")  # b"foo"
# snapshot: unnecessary-encode-utf8
"foo".encode(encoding="utf-8")  # b"foo"
```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:2:1
  |
2 | "foo".encode("utf-8")  # b"foo"
  | ^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
  |
1 | # snapshot: unnecessary-encode-utf8
  - "foo".encode("utf-8")  # b"foo"
2 + b"foo"  # b"foo"
3 | # snapshot: unnecessary-encode-utf8
  |


error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:4:1
  |
4 | "foo".encode("u8")  # b"foo"
  | ^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
  |
3 | # snapshot: unnecessary-encode-utf8
  - "foo".encode("u8")  # b"foo"
4 + b"foo"  # b"foo"
5 | # snapshot: unnecessary-encode-utf8
  |


error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:6:1
  |
6 | "foo".encode()  # b"foo"
  | ^^^^^^^^^^^^^^
help: Rewrite as bytes literal
  |
5 | # snapshot: unnecessary-encode-utf8
  - "foo".encode()  # b"foo"
6 + b"foo"  # b"foo"
7 | # snapshot: unnecessary-encode-utf8
  |


error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:8:1
  |
8 | "foo".encode("UTF8")  # b"foo"
  | ^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
  |
7 | # snapshot: unnecessary-encode-utf8
  - "foo".encode("UTF8")  # b"foo"
8 + b"foo"  # b"foo"
9 | # snapshot: unnecessary-encode-utf8
  |


error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:10:1
   |
10 | U"foo".encode("utf-8")  # b"foo"
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
9  | # snapshot: unnecessary-encode-utf8
   - U"foo".encode("utf-8")  # b"foo"
10 + b"foo"  # b"foo"
11 | # snapshot: unnecessary-encode-utf8
   |


error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:12:1
   |
12 | "foo".encode(encoding="utf-8")  # b"foo"
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
11 | # snapshot: unnecessary-encode-utf8
   - "foo".encode(encoding="utf-8")  # b"foo"
12 + b"foo"  # b"foo"
13 | # snapshot: unnecessary-encode-utf8
   |
```

A multiline literal retains its spelling.

```py
# snapshot: unnecessary-encode-utf8
"""
Lorem

Ipsum
""".encode(
    "utf-8"
)
```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:14:1
   |
14 | / """
15 | | Lorem
16 | |
17 | | Ipsum
18 | | """.encode(
19 | |     "utf-8"
20 | | )
   | |_^
help: Rewrite as bytes literal
   |
13 | # snapshot: unnecessary-encode-utf8
   - """
14 + b"""
15 | Lorem
16 |
17 | Ipsum
   - """.encode(
   -     "utf-8"
   - )
18 + """
19 | (
   |
```

Implicitly concatenated literals each receive the bytes prefix.

```py
(
    # snapshot: unnecessary-encode-utf8
    "Lorem "
    "Ipsum".encode()
)
```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:23:5
   |
23 | /     "Lorem "
24 | |     "Ipsum".encode()
   | |____________________^
help: Rewrite as bytes literal
   |
22 |     # snapshot: unnecessary-encode-utf8
   -     "Lorem "
   -     "Ipsum".encode()
23 +     b"Lorem "
24 +     b"Ipsum"
25 | )
   |
```

Comments between concatenated literals remain in place.

```py
(
    # snapshot: unnecessary-encode-utf8
    "Lorem "  # Comment
    "Ipsum".encode()  # Comment
)
```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:28:5
   |
28 | /     "Lorem "  # Comment
29 | |     "Ipsum".encode()  # Comment
   | |____________________^
help: Rewrite as bytes literal
   |
27 |     # snapshot: unnecessary-encode-utf8
   -     "Lorem "  # Comment
   -     "Ipsum".encode()  # Comment
28 +     b"Lorem "  # Comment
29 +     b"Ipsum"  # Comment
30 | )
   |
```

Adjacent literals on one line are converted together.

```py
(
    # snapshot: unnecessary-encode-utf8
    "Lorem " "Ipsum".encode()
)

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:33:5
   |
33 |     "Lorem " "Ipsum".encode()
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
32 |     # snapshot: unnecessary-encode-utf8
   -     "Lorem " "Ipsum".encode()
33 +     b"Lorem " b"Ipsum"
34 | )
   |
```

A variable receiver is not rewritten.

```py
string = "hello there"
string.encode("utf-8")

```

Calls with custom error handling are not rewritten.

```py
"foo".encode("utf-8", errors="replace")
"foo".encode("utf-8", "replace")
"foo".encode(errors="replace")
"foo".encode(encoding="utf-8", errors="replace")

```

Custom error handling is also retained for Unicode strings.

```py
"unicode text©".encode("utf-8", errors="replace")
"unicode text©".encode("utf-8", "replace")
"unicode text©".encode(errors="replace")
"unicode text©".encode(encoding="utf-8", errors="replace")

```

For non-ASCII literals, the default encoding argument is removed while the `encode` call remains.
A call without an explicit encoding is accepted.

```py
# snapshot: unnecessary-encode-utf8
"unicode text©".encode("utf-8")  # "unicode text©".encode()
"unicode text©".encode()
# snapshot: unnecessary-encode-utf8
"unicode text©".encode(encoding="UTF8")  # "unicode text©".encode()

```

```snapshot
error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
  --> src/mdtest_snippet.py:50:1
   |
50 | "unicode text©".encode("utf-8")  # "unicode text©".encode()
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `encoding` argument
   |
49 | # snapshot: unnecessary-encode-utf8
   - "unicode text©".encode("utf-8")  # "unicode text©".encode()
50 + "unicode text©".encode()  # "unicode text©".encode()
51 | "unicode text©".encode()
   |


error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
  --> src/mdtest_snippet.py:53:1
   |
53 | "unicode text©".encode(encoding="UTF8")  # "unicode text©".encode()
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `encoding` argument
   |
52 | # snapshot: unnecessary-encode-utf8
   - "unicode text©".encode(encoding="UTF8")  # "unicode text©".encode()
53 + "unicode text©".encode()  # "unicode text©".encode()
54 |
   |
```

A Unicode string prefix can be replaced by a bytes prefix.

```py
# snapshot: unnecessary-encode-utf8
u"foo".encode("utf-8")  # b"foo"
```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:56:1
   |
56 | u"foo".encode("utf-8")  # b"foo"
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
55 | # snapshot: unnecessary-encode-utf8
   - u"foo".encode("utf-8")  # b"foo"
56 + b"foo"  # b"foo"
57 | # snapshot: unnecessary-encode-utf8
   |
```

The same conversion applies inside another call.

```py
# snapshot: unnecessary-encode-utf8
print("foo".encode())  # print(b"foo")

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:58:7
   |
58 | print("foo".encode())  # print(b"foo")
   |       ^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
57 | # snapshot: unnecessary-encode-utf8
   - print("foo".encode())  # print(b"foo")
58 + print(b"foo")  # print(b"foo")
59 |
   |
```

Parentheses around concatenated strings remain in the replacement.

```py
# snapshot: unnecessary-encode-utf8
(
    "abc"
    "def"
).encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:61:1
   |
61 | / (
62 | |     "abc"
63 | |     "def"
64 | | ).encode()
   | |__________^
help: Rewrite as bytes literal
   |
61 | (
   -     "abc"
   -     "def"
   - ).encode()
62 +     b"abc"
63 +     b"def"
64 + )
65 |
   |
```

Nested parentheses remain too.

```py
# snapshot: unnecessary-encode-utf8
((
    "abc"
    "def"
)).encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:67:1
   |
67 | / ((
68 | |     "abc"
69 | |     "def"
70 | | )).encode()
   | |___________^
help: Rewrite as bytes literal
   |
67 | ((
   -     "abc"
   -     "def"
   - )).encode()
68 +     b"abc"
69 +     b"def"
70 + ))
71 |
   |
```

Unicode strings inside parentheses also keep the call and lose only the default encoding argument.

```py
# snapshot: unnecessary-encode-utf8
("unicode text©").encode("utf-8")
# snapshot: unnecessary-encode-utf8
("unicode text©").encode(encoding="utf-8")

```

```snapshot
error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
  --> src/mdtest_snippet.py:73:1
   |
73 | ("unicode text©").encode("utf-8")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `encoding` argument
   |
72 | # snapshot: unnecessary-encode-utf8
   - ("unicode text©").encode("utf-8")
73 + ("unicode text©").encode()
74 | # snapshot: unnecessary-encode-utf8
   |


error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
  --> src/mdtest_snippet.py:75:1
   |
75 | ("unicode text©").encode(encoding="utf-8")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `encoding` argument
   |
74 | # snapshot: unnecessary-encode-utf8
   - ("unicode text©").encode(encoding="utf-8")
75 + ("unicode text©").encode()
76 |
   |
```

The same ASCII conversion is checked inside an invalid quoted annotation without panicking
([#11736](https://github.com/astral-sh/ruff/issues/11736)).

```py
# snapshot: unnecessary-encode-utf8
x: '"foo".encode("utf-8")'
```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:78:5
   |
78 | x: '"foo".encode("utf-8")'
   |     ^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
77 | # snapshot: unnecessary-encode-utf8
   - x: '"foo".encode("utf-8")'
78 + x: 'b"foo"'
79 | # snapshot: unnecessary-encode-utf8
   |
```

A parenthesized pair of adjacent ASCII strings becomes a pair of bytes literals.

```py
# snapshot: unnecessary-encode-utf8
("a" "b").encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:80:1
   |
80 | ("a" "b").encode()
   | ^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
79 | # snapshot: unnecessary-encode-utf8
   - ("a" "b").encode()
80 + (b"a" b"b")
   |
```

<!-- fmt:on -->

## Formatted strings and encoding variables

Ruff keeps a formatted string's `encode` call and removes an explicit UTF-8 encoding argument.

<!-- fmt:off -->

```py
bar = "bar"
# snapshot: unnecessary-encode-utf8
f"foo{bar}".encode("utf-8")

```

```snapshot
error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
 --> src/mdtest_snippet.py:3:1
  |
3 | f"foo{bar}".encode("utf-8")
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `encoding` argument
  |
2 | # snapshot: unnecessary-encode-utf8
  - f"foo{bar}".encode("utf-8")
3 + f"foo{bar}".encode()
4 |
  |
```

A non-UTF-8 encoding supplied by a variable is retained. The UTF-8 argument is also removed from
a formatted string with debug expressions.

```py
encoding = "latin"
"foo".encode(encoding)
f"foo{bar}".encode(encoding)
# snapshot: unnecessary-encode-utf8
f"{a=} {b=}".encode(
    "utf-8",
)

```

```snapshot
error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
  --> src/mdtest_snippet.py:9:1
   |
 9 | / f"{a=} {b=}".encode(
10 | |     "utf-8",
11 | | )
   | |_^
help: Remove unnecessary `encoding` argument
   |
8  | # snapshot: unnecessary-encode-utf8
   - f"{a=} {b=}".encode(
   -     "utf-8",
   - )
9  + f"{a=} {b=}".encode()
10 |
   |
```

Parentheses around the formatted string do not change either positional or keyword argument removal.

```py
# snapshot: unnecessary-encode-utf8
(f"foo{bar}").encode("utf-8")

```

```snapshot
error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
  --> src/mdtest_snippet.py:14:1
   |
14 | (f"foo{bar}").encode("utf-8")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `encoding` argument
   |
13 | # snapshot: unnecessary-encode-utf8
   - (f"foo{bar}").encode("utf-8")
14 + (f"foo{bar}").encode()
15 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
(f"foo{bar}").encode(encoding="utf-8")

```

```snapshot
error[UP012]: Unnecessary UTF-8 `encoding` argument to `encode`
  --> src/mdtest_snippet.py:17:1
   |
17 | (f"foo{bar}").encode(encoding="utf-8")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `encoding` argument
   |
16 | # snapshot: unnecessary-encode-utf8
   - (f"foo{bar}").encode(encoding="utf-8")
17 + (f"foo{bar}").encode()
18 |
   |
```

Template strings do not have an `encode` method, so Ruff does not rewrite these calls.

```py
(t"foo{bar}").encode("utf-8")
(t"foo{bar}").encode(encoding="utf-8")

```

<!-- fmt:on -->

## Raw string prefixes

An ASCII raw string can become a raw bytes literal without changing the backslashes in its source.
Ruff preserves the capitalization of the raw prefix.

<!-- fmt:off -->

```py
# snapshot: unnecessary-encode-utf8
r"foo\o".encode("utf-8")  # br"foo\o"

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:2:1
  |
2 | r"foo\o".encode("utf-8")  # br"foo\o"
  | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
  |
1 | # snapshot: unnecessary-encode-utf8
  - r"foo\o".encode("utf-8")  # br"foo\o"
2 + br"foo\o"  # br"foo\o"
3 |
  |
```

```py
# snapshot: unnecessary-encode-utf8
R"foo\o".encode("utf-8")  # br"foo\o"

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:5:1
  |
5 | R"foo\o".encode("utf-8")  # br"foo\o"
  | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
  |
4 | # snapshot: unnecessary-encode-utf8
  - R"foo\o".encode("utf-8")  # br"foo\o"
5 + bR"foo\o"  # br"foo\o"
  |
```

<!-- fmt:on -->

## Escapes and implicit concatenation

A backslash at the end of a multiline literal remains in place when Ruff adds the bytes prefix.

<!-- fmt:off -->

```py
# snapshot: unnecessary-encode-utf8
'''\
'''.encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:2:1
  |
2 | / '''\
3 | | '''.encode()
  | |____________^
help: Rewrite as bytes literal
  |
1 | # snapshot: unnecessary-encode-utf8
  - '''\
  - '''.encode()
2 + b'''\
3 + '''
4 |
  |
```

The bytes prefix is applied separately to each segment in an implicit concatenation, including raw
segments and segments spelling control-character escapes.

```py
# snapshot: unnecessary-encode-utf8
("a" "\b").encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:6:1
  |
6 | ("a" "\b").encode()
  | ^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
  |
5 | # snapshot: unnecessary-encode-utf8
  - ("a" "\b").encode()
6 + (b"a" b"\b")
7 |
  |
```

```py
# snapshot: unnecessary-encode-utf8
("\a" "b").encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
 --> src/mdtest_snippet.py:9:1
  |
9 | ("\a" "b").encode()
  | ^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
8  | # snapshot: unnecessary-encode-utf8
   - ("\a" "b").encode()
9  + (b"\a" b"b")
10 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
("\a" r"\b").encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:12:1
   |
12 | ("\a" r"\b").encode()
   | ^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
11 | # snapshot: unnecessary-encode-utf8
   - ("\a" r"\b").encode()
12 + (b"\a" br"\b")
13 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
(r"\a" "\b").encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:15:1
   |
15 | (r"\a" "\b").encode()
   | ^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
14 | # snapshot: unnecessary-encode-utf8
   - (r"\a" "\b").encode()
15 + (br"\a" b"\b")
16 |
   |
```

Escaped quotation marks and backslashes keep their source spelling in the bytes literal.

```py
# snapshot: unnecessary-encode-utf8
"\'".encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:18:1
   |
18 | "\'".encode()
   | ^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
17 | # snapshot: unnecessary-encode-utf8
   - "\'".encode()
18 + b"\'"
19 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
'\\\\\\\\ '.encode()  # 4 backslashes

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:21:1
   |
21 | '\\\\\\\\ '.encode()  # 4 backslashes
   | ^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
20 | # snapshot: unnecessary-encode-utf8
   - '\\\\\\\\ '.encode()  # 4 backslashes
21 + b'\\\\\\\\ '  # 4 backslashes
22 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
'\\\\\\\  '.encode()  # `\ ` is invalid but only causes a SyntaxWarning

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:24:1
   |
24 | '\\\\\\\  '.encode()  # `\ ` is invalid but only causes a SyntaxWarning
   | ^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
23 | # snapshot: unnecessary-encode-utf8
   - '\\\\\\\  '.encode()  # `\ ` is invalid but only causes a SyntaxWarning
24 + b'\\\\\\\  '  # `\ ` is invalid but only causes a SyntaxWarning
25 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
'\\a'.encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:27:1
   |
27 | '\\a'.encode()
   | ^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
26 | # snapshot: unnecessary-encode-utf8
   - '\\a'.encode()
27 + b'\\a'
28 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
'a\\\b'.encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:30:1
   |
30 | 'a\\\b'.encode()
   | ^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
29 | # snapshot: unnecessary-encode-utf8
   - 'a\\\b'.encode()
30 + b'a\\\b'
31 |
   |
```

```py
# snapshot: unnecessary-encode-utf8
'\\ u0000 '.encode()

```

```snapshot
error[UP012]: Unnecessary call to `encode` as UTF-8
  --> src/mdtest_snippet.py:33:1
   |
33 | '\\ u0000 '.encode()
   | ^^^^^^^^^^^^^^^^^^^^
help: Rewrite as bytes literal
   |
32 | # snapshot: unnecessary-encode-utf8
   - '\\ u0000 '.encode()
33 + b'\\ u0000 '
34 |
   |
```

Unicode escapes and invalid octal escapes are left unchanged. A non-UTF-8 encoding also remains
unchanged, including in a regression involving a NUL escape
([#24389](https://github.com/astral-sh/ruff/issues/24389)).

```py
"\N{DIGIT ONE}".encode()
"\u0031".encode()
"\U00000031".encode()

'\477'.encode()

"\
" "\u0001".encode()
IMR_HEADER = "$IMURAW\0".encode("ascii")
"\000\N{DIGIT ONE}".encode()

```

<!-- fmt:on -->
