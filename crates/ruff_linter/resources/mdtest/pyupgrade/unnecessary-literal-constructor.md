# `unnecessary-literal-constructor` (`UP018`)

```toml
target-version = "py315"
lint.select = ["UP018"]
```

## Literal constructors and expression context

Ruff replaces supported builtin constructor calls with equivalent literals. A fix that removes an
intervening comment is unsafe; the ordinary replacements are safe.

<!-- fmt:off -->

Conversions that require work, variadic arguments, or encoding are not replaced. An implicitly
concatenated string is still a literal.

```py
str(1)
str(*a)
str("foo", *a)
str(**k)
str("foo", **k)
str("foo", encoding="UTF-8")
# snapshot: unnecessary-literal-constructor
str("foo"
    "bar")
```

```snapshot
error[UP018]: Unnecessary `str` call (rewrite as a literal)
 --> src/mdtest_snippet.py:8:1
  |
8 | / str("foo"
9 | |     "bar")
  | |__________^
help: Replace with string literal
  |
7 | # snapshot: unnecessary-literal-constructor
  - str("foo"
8 + ("foo"
9 |     "bar")
  |
```

Byte literals follow the same distinction.

```py
str(b"foo")
bytes("foo", encoding="UTF-8")
bytes(*a)
bytes("foo", *a)
bytes("foo", **a)
# snapshot: unnecessary-literal-constructor
bytes(b"foo"
      b"bar")
```

```snapshot
error[UP018]: Unnecessary `bytes` call (rewrite as a literal)
  --> src/mdtest_snippet.py:16:1
   |
16 | / bytes(b"foo"
17 | |       b"bar")
   | |_____________^
help: Replace with bytes literal
   |
15 | # snapshot: unnecessary-literal-constructor
   - bytes(b"foo"
16 + (b"foo"
17 |       b"bar")
   |
```

Nonliteral or nontrivial arguments are not replaced. An integer result used as an attribute receiver
still needs parentheses.

```py
bytes("foo")
bytes(1)
f"{f'{str()}'}"
int(1.0)
int("1")
int(b"11")
int(10, base=2)
int("10", base=2)
int("10", 2)
float("1.0")
float(b"1.0")
bool(1)
bool(0)
bool("foo")
bool("")
bool(b"")
bool(1.0)
# snapshot: unnecessary-literal-constructor
int().denominator
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:36:1
   |
36 | int().denominator
   | ^^^^^
help: Replace with integer literal
   |
35 | # snapshot: unnecessary-literal-constructor
   - int().denominator
36 + (0).denominator
37 |
   |
```

An empty constructor becomes its default literal; a constructor around a literal unwraps it.

```py

# snapshot: unnecessary-literal-constructor
str()
# snapshot: unnecessary-literal-constructor
str("foo")
```

```snapshot
error[UP018]: Unnecessary `str` call (rewrite as a literal)
  --> src/mdtest_snippet.py:39:1
   |
39 | str()
   | ^^^^^
help: Replace with string literal
   |
38 | # snapshot: unnecessary-literal-constructor
   - str()
39 + ""
40 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `str` call (rewrite as a literal)
  --> src/mdtest_snippet.py:41:1
   |
41 | str("foo")
   | ^^^^^^^^^^
help: Replace with string literal
   |
40 | # snapshot: unnecessary-literal-constructor
   - str("foo")
41 + "foo"
42 | # snapshot: unnecessary-literal-constructor
   |
```

Multiline string and byte literals retain their spelling.

```py
# snapshot: unnecessary-literal-constructor
str("""
foo""")
```

```snapshot
error[UP018]: Unnecessary `str` call (rewrite as a literal)
  --> src/mdtest_snippet.py:43:1
   |
43 | / str("""
44 | | foo""")
   | |_______^
help: Replace with string literal
   |
42 | # snapshot: unnecessary-literal-constructor
   - str("""
   - foo""")
43 + """
44 + foo"""
45 | # snapshot: unnecessary-literal-constructor
   |
```

```py
# snapshot: unnecessary-literal-constructor
bytes()
# snapshot: unnecessary-literal-constructor
bytes(b"foo")
# snapshot: unnecessary-literal-constructor
bytes(b"""
foo""")
```

```snapshot
error[UP018]: Unnecessary `bytes` call (rewrite as a literal)
  --> src/mdtest_snippet.py:46:1
   |
46 | bytes()
   | ^^^^^^^
help: Replace with bytes literal
   |
45 | # snapshot: unnecessary-literal-constructor
   - bytes()
46 + b""
47 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `bytes` call (rewrite as a literal)
  --> src/mdtest_snippet.py:48:1
   |
48 | bytes(b"foo")
   | ^^^^^^^^^^^^^
help: Replace with bytes literal
   |
47 | # snapshot: unnecessary-literal-constructor
   - bytes(b"foo")
48 + b"foo"
49 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `bytes` call (rewrite as a literal)
  --> src/mdtest_snippet.py:50:1
   |
50 | / bytes(b"""
51 | | foo""")
   | |_______^
help: Replace with bytes literal
   |
49 | # snapshot: unnecessary-literal-constructor
   - bytes(b"""
   - foo""")
50 + b"""
51 + foo"""
52 | # snapshot: unnecessary-literal-constructor
   |
```

An empty string inside an f-string uses a compatible quote style; numeric constructors produce
numeric literals.

```py
# snapshot: unnecessary-literal-constructor
f"{str()}"
# snapshot: unnecessary-literal-constructor
int()
# snapshot: unnecessary-literal-constructor
int(1)
# snapshot: unnecessary-literal-constructor
float()
# snapshot: unnecessary-literal-constructor
float(1.0)
```

```snapshot
error[UP018]: Unnecessary `str` call (rewrite as a literal)
  --> src/mdtest_snippet.py:53:4
   |
53 | f"{str()}"
   |    ^^^^^
help: Replace with string literal
   |
52 | # snapshot: unnecessary-literal-constructor
   - f"{str()}"
53 + f"{''}"
54 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:55:1
   |
55 | int()
   | ^^^^^
help: Replace with integer literal
   |
54 | # snapshot: unnecessary-literal-constructor
   - int()
55 + 0
56 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:57:1
   |
57 | int(1)
   | ^^^^^^
help: Replace with integer literal
   |
56 | # snapshot: unnecessary-literal-constructor
   - int(1)
57 + 1
58 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `float` call (rewrite as a literal)
  --> src/mdtest_snippet.py:59:1
   |
59 | float()
   | ^^^^^^^
help: Replace with float literal
   |
58 | # snapshot: unnecessary-literal-constructor
   - float()
59 + 0.0
60 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `float` call (rewrite as a literal)
  --> src/mdtest_snippet.py:61:1
   |
61 | float(1.0)
   | ^^^^^^^^^^
help: Replace with float literal
   |
60 | # snapshot: unnecessary-literal-constructor
   - float(1.0)
61 + 1.0
62 | # snapshot: unnecessary-literal-constructor
   |
```

Boolean constructors retain the corresponding boolean value.

```py
# snapshot: unnecessary-literal-constructor
bool()
# snapshot: unnecessary-literal-constructor
bool(True)
# error: 1 [unnecessary-literal-constructor] "Unnecessary `bool` call (rewrite as a literal)"
bool(False)
```

```snapshot
error[UP018]: Unnecessary `bool` call (rewrite as a literal)
  --> src/mdtest_snippet.py:63:1
   |
63 | bool()
   | ^^^^^^
help: Replace with boolean literal
   |
62 | # snapshot: unnecessary-literal-constructor
   - bool()
63 + False
64 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `bool` call (rewrite as a literal)
  --> src/mdtest_snippet.py:65:1
   |
65 | bool(True)
   | ^^^^^^^^^^
help: Replace with boolean literal
   |
64 | # snapshot: unnecessary-literal-constructor
   - bool(True)
65 + True
66 | # error: 1 [unnecessary-literal-constructor] "Unnecessary `bool` call (rewrite as a literal)"
   |
```

Integer literals used as attribute receivers remain parenthesized.

```py

# snapshot: unnecessary-literal-constructor
int(1).denominator
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:70:1
   |
70 | int(1).denominator
   | ^^^^^^
help: Replace with integer literal
   |
69 | # snapshot: unnecessary-literal-constructor
   - int(1).denominator
70 + (1).denominator
71 |
   |
```

Unary signs are preserved in numeric literals.

```py

# snapshot: unnecessary-literal-constructor
int(+1)
# snapshot: unnecessary-literal-constructor
int(-1)
# snapshot: unnecessary-literal-constructor
float(+1.0)
# snapshot: unnecessary-literal-constructor
float(-1.0)
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:73:1
   |
73 | int(+1)
   | ^^^^^^^
help: Replace with integer literal
   |
72 | # snapshot: unnecessary-literal-constructor
   - int(+1)
73 + +1
74 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:75:1
   |
75 | int(-1)
   | ^^^^^^^
help: Replace with integer literal
   |
74 | # snapshot: unnecessary-literal-constructor
   - int(-1)
75 + -1
76 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `float` call (rewrite as a literal)
  --> src/mdtest_snippet.py:77:1
   |
77 | float(+1.0)
   | ^^^^^^^^^^^
help: Replace with float literal
   |
76 | # snapshot: unnecessary-literal-constructor
   - float(+1.0)
77 + +1.0
78 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `float` call (rewrite as a literal)
  --> src/mdtest_snippet.py:79:1
   |
79 | float(-1.0)
   | ^^^^^^^^^^^
help: Replace with float literal
   |
78 | # snapshot: unnecessary-literal-constructor
   - float(-1.0)
79 + -1.0
80 |
   |
```

A unary operand may need parentheses in its surrounding expression
([#15859](https://github.com/astral-sh/ruff/issues/15859)).

```py


# snapshot: unnecessary-literal-constructor
int(-1) ** 0                 # (-1) ** 0
# snapshot: unnecessary-literal-constructor
2 ** int(-1)                 # 2 ** -1
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:83:1
   |
83 | int(-1) ** 0                 # (-1) ** 0
   | ^^^^^^^
help: Replace with integer literal
   |
82 | # snapshot: unnecessary-literal-constructor
   - int(-1) ** 0                 # (-1) ** 0
83 + (-1) ** 0                 # (-1) ** 0
84 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:85:6
   |
85 | 2 ** int(-1)                 # 2 ** -1
   |      ^^^^^^^
help: Replace with integer literal
   |
84 | # snapshot: unnecessary-literal-constructor
   - 2 ** int(-1)                 # 2 ** -1
85 + 2 ** (-1)                 # 2 ** -1
86 |
   |
```

Subscript positions retain the grouping around the unary literal.

```py

# snapshot: unnecessary-literal-constructor
int(-1)[0]                   # (-1)[0]
# snapshot: unnecessary-literal-constructor
2[int(-1)]                   # 2[-1]
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:88:1
   |
88 | int(-1)[0]                   # (-1)[0]
   | ^^^^^^^
help: Replace with integer literal
   |
87 | # snapshot: unnecessary-literal-constructor
   - int(-1)[0]                   # (-1)[0]
88 + (-1)[0]                   # (-1)[0]
89 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:90:3
   |
90 | 2[int(-1)]                   # 2[-1]
   |   ^^^^^^^
help: Replace with integer literal
   |
89 | # snapshot: unnecessary-literal-constructor
   - 2[int(-1)]                   # 2[-1]
90 + 2[(-1)]                   # 2[-1]
91 |
   |
```

The grouping is also retained for a call receiver or argument.

```py

# snapshot: unnecessary-literal-constructor
int(-1)(0)                   # (-1)(0)
# snapshot: unnecessary-literal-constructor
2(int(-1))                   # 2(-1)
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:93:1
   |
93 | int(-1)(0)                   # (-1)(0)
   | ^^^^^^^
help: Replace with integer literal
   |
92 | # snapshot: unnecessary-literal-constructor
   - int(-1)(0)                   # (-1)(0)
93 + (-1)(0)                   # (-1)(0)
94 | # snapshot: unnecessary-literal-constructor
   |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
  --> src/mdtest_snippet.py:95:3
   |
95 | 2(int(-1))                   # 2(-1)
   |   ^^^^^^^
help: Replace with integer literal
   |
94 | # snapshot: unnecessary-literal-constructor
   - 2(int(-1))                   # 2(-1)
95 + 2((-1))                   # 2(-1)
96 |
   |
```

Attribute access and `await` preserve the required unary grouping.

```py

# snapshot: unnecessary-literal-constructor
float(-1.0).foo              # (-1.0).foo

# snapshot: unnecessary-literal-constructor
await int(-1)                # await (-1)
```

```snapshot
error[UP018]: Unnecessary `float` call (rewrite as a literal)
  --> src/mdtest_snippet.py:98:1
   |
98 | float(-1.0).foo              # (-1.0).foo
   | ^^^^^^^^^^^
help: Replace with float literal
   |
97 | # snapshot: unnecessary-literal-constructor
   - float(-1.0).foo              # (-1.0).foo
98 + (-1.0).foo              # (-1.0).foo
99 |
   |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
   --> src/mdtest_snippet.py:101:7
    |
101 | await int(-1)                # await (-1)
    |       ^^^^^^^
help: Replace with integer literal
    |
100 | # snapshot: unnecessary-literal-constructor
    - await int(-1)                # await (-1)
101 + await (-1)                # await (-1)
102 |
    |
```

Positive signs follow the same precedence rules.

```py


# snapshot: unnecessary-literal-constructor
int(+1) ** 0
# snapshot: unnecessary-literal-constructor
float(+1.0)()
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
   --> src/mdtest_snippet.py:105:1
    |
105 | int(+1) ** 0
    | ^^^^^^^
help: Replace with integer literal
    |
104 | # snapshot: unnecessary-literal-constructor
    - int(+1) ** 0
105 + (+1) ** 0
106 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `float` call (rewrite as a literal)
   --> src/mdtest_snippet.py:107:1
    |
107 | float(+1.0)()
    | ^^^^^^^^^^^
help: Replace with float literal
    |
106 | # snapshot: unnecessary-literal-constructor
    - float(+1.0)()
107 + (+1.0)()
108 |
    |
```

Removing a comment inside a multiline constructor makes the fix unsafe.

```py


# snapshot: unnecessary-literal-constructor
str(
    '''Lorem
    ipsum'''  # Comment
).foo
```

```snapshot
error[UP018]: Unnecessary `str` call (rewrite as a literal)
   --> src/mdtest_snippet.py:111:1
    |
111 | / str(
112 | |     '''Lorem
113 | |     ipsum'''  # Comment
114 | | ).foo
    | |_^
help: Replace with string literal
    |
110 | # snapshot: unnecessary-literal-constructor
    - str(
    -     '''Lorem
    -     ipsum'''  # Comment
    - ).foo
111 + '''Lorem
112 +     ipsum'''.foo
113 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A replacement next to `and` receives required spacing
([#17606](https://github.com/astral-sh/ruff/issues/17606)).

```py

# snapshot: unnecessary-literal-constructor
bool(True)and None
# snapshot: unnecessary-literal-constructor
int(1)and None
# snapshot: unnecessary-literal-constructor
float(1.)and None
# snapshot: unnecessary-literal-constructor
bool(True)and()
```

```snapshot
error[UP018]: Unnecessary `bool` call (rewrite as a literal)
   --> src/mdtest_snippet.py:117:1
    |
117 | bool(True)and None
    | ^^^^^^^^^^
help: Replace with boolean literal
    |
116 | # snapshot: unnecessary-literal-constructor
    - bool(True)and None
117 + True and None
118 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `int` call (rewrite as a literal)
   --> src/mdtest_snippet.py:119:1
    |
119 | int(1)and None
    | ^^^^^^
help: Replace with integer literal
    |
118 | # snapshot: unnecessary-literal-constructor
    - int(1)and None
119 + 1 and None
120 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `float` call (rewrite as a literal)
   --> src/mdtest_snippet.py:121:1
    |
121 | float(1.)and None
    | ^^^^^^^^^
help: Replace with float literal
    |
120 | # snapshot: unnecessary-literal-constructor
    - float(1.)and None
121 + 1. and None
122 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `bool` call (rewrite as a literal)
   --> src/mdtest_snippet.py:123:1
    |
123 | bool(True)and()
    | ^^^^^^^^^^
help: Replace with boolean literal
    |
122 | # snapshot: unnecessary-literal-constructor
    - bool(True)and()
123 + True and()
124 |
    |
```

Template strings are not treated as native literals.

```py


str(t"hey")
```

Implicitly concatenated strings are preserved, including as attribute receivers.

```py

# snapshot: unnecessary-literal-constructor
str("A" "B")
# snapshot: unnecessary-literal-constructor
str("A" "B").lower()
```

```snapshot
error[UP018]: Unnecessary `str` call (rewrite as a literal)
   --> src/mdtest_snippet.py:129:1
    |
129 | str("A" "B")
    | ^^^^^^^^^^^^
help: Replace with string literal
    |
128 | # snapshot: unnecessary-literal-constructor
    - str("A" "B")
129 + "A" "B"
130 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `str` call (rewrite as a literal)
   --> src/mdtest_snippet.py:131:1
    |
131 | str("A" "B").lower()
    | ^^^^^^^^^^^^
help: Replace with string literal
    |
130 | # snapshot: unnecessary-literal-constructor
    - str("A" "B").lower()
131 + "A" "B".lower()
132 | # snapshot: unnecessary-literal-constructor
    |
```

Multiline concatenation is parenthesized; a supported keyword argument can be unwrapped too.

```py
# snapshot: unnecessary-literal-constructor
str(
    "A"
    "B"
)
# snapshot: unnecessary-literal-constructor
str(object="!")
```

```snapshot
error[UP018]: Unnecessary `str` call (rewrite as a literal)
   --> src/mdtest_snippet.py:133:1
    |
133 | / str(
134 | |     "A"
135 | |     "B"
136 | | )
    | |_^
help: Replace with string literal
    |
132 | # snapshot: unnecessary-literal-constructor
    - str(
    -     "A"
    -     "B"
    - )
133 + ("A"
134 +     "B")
135 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `str` call (rewrite as a literal)
   --> src/mdtest_snippet.py:138:1
    |
138 | str(object="!")
    | ^^^^^^^^^^^^^^^
help: Replace with string literal
    |
137 | # snapshot: unnecessary-literal-constructor
    - str(object="!")
138 + "!"
139 | # snapshot: unnecessary-literal-constructor
    |
```

Complex-number constructors become the corresponding complex literal.

```py
# snapshot: unnecessary-literal-constructor
complex(1j)
# snapshot: unnecessary-literal-constructor
complex(real=1j)
# snapshot: unnecessary-literal-constructor
complex()
# error: 1 [unnecessary-literal-constructor] "Unnecessary `complex` call (rewrite as a literal)"
complex(0j)
# error: 1 [unnecessary-literal-constructor] "Unnecessary `complex` call (rewrite as a literal)"
complex(real=0j)
```

```snapshot
error[UP018]: Unnecessary `complex` call (rewrite as a literal)
   --> src/mdtest_snippet.py:140:1
    |
140 | complex(1j)
    | ^^^^^^^^^^^
help: Replace with complex literal
    |
139 | # snapshot: unnecessary-literal-constructor
    - complex(1j)
140 + 1j
141 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `complex` call (rewrite as a literal)
   --> src/mdtest_snippet.py:142:1
    |
142 | complex(real=1j)
    | ^^^^^^^^^^^^^^^^
help: Replace with complex literal
    |
141 | # snapshot: unnecessary-literal-constructor
    - complex(real=1j)
142 + 1j
143 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `complex` call (rewrite as a literal)
   --> src/mdtest_snippet.py:144:1
    |
144 | complex()
    | ^^^^^^^^^
help: Replace with complex literal
    |
143 | # snapshot: unnecessary-literal-constructor
    - complex()
144 + 0j
145 | # error: 1 [unnecessary-literal-constructor] "Unnecessary `complex` call (rewrite as a literal)"
    |
```

An attribute receiver preserves its surrounding parentheses when present.

```py
# snapshot: unnecessary-literal-constructor
(complex(0j)).real
# snapshot: unnecessary-literal-constructor
complex(1j).real
# error: 1 [unnecessary-literal-constructor] "Unnecessary `complex` call (rewrite as a literal)"
complex(real=1j).real

```

```snapshot
error[UP018]: Unnecessary `complex` call (rewrite as a literal)
   --> src/mdtest_snippet.py:150:2
    |
150 | (complex(0j)).real
    |  ^^^^^^^^^^^
help: Replace with complex literal
    |
149 | # snapshot: unnecessary-literal-constructor
    - (complex(0j)).real
150 + (0j).real
151 | # snapshot: unnecessary-literal-constructor
    |


error[UP018]: Unnecessary `complex` call (rewrite as a literal)
   --> src/mdtest_snippet.py:152:1
    |
152 | complex(1j).real
    | ^^^^^^^^^^^
help: Replace with complex literal
    |
151 | # snapshot: unnecessary-literal-constructor
    - complex(1j).real
152 + 1j.real
153 | # error: 1 [unnecessary-literal-constructor] "Unnecessary `complex` call (rewrite as a literal)"
    |
```

<!-- fmt:on -->

## Line breaks after unary signs

The replacement keeps parentheses around a unary operand when its sign and value are separated by a
line break.

<!-- fmt:off -->

```py

# snapshot: unnecessary-literal-constructor
int(-
    1)
```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
 --> src/mdtest_snippet.py:3:1
  |
3 | / int(-
4 | |     1)
  | |______^
help: Replace with integer literal
  |
2 | # snapshot: unnecessary-literal-constructor
  - int(-
3 + (-
4 |     1)
  |
```

```py

# snapshot: unnecessary-literal-constructor
int(+
    1)

```

```snapshot
error[UP018]: Unnecessary `int` call (rewrite as a literal)
 --> src/mdtest_snippet.py:7:1
  |
7 | / int(+
8 | |     1)
  | |______^
help: Replace with integer literal
  |
6 | # snapshot: unnecessary-literal-constructor
  - int(+
7 + (+
8 |     1)
  |
```

<!-- fmt:on -->
