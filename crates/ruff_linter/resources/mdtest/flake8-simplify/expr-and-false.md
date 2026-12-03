# `expr-and-false` (`SIM223`)

```toml
target-version = "py315"
lint.select = ["SIM223"]
```

## Boolean literal operands

In a condition, an `and` expression ending in `False` can be replaced with `False`, including a nested expression. The fix is unsafe.

<!-- fmt:off -->

```py
if a and False:  # snapshot: expr-and-false
    pass

if (a or b) and False:  # snapshot: expr-and-false
    pass

if a or (b and False):  # snapshot: expr-and-false
    pass

```

```snapshot
error[SIM223]: Use `False` instead of `... and False`
 --> src/mdtest_snippet.py:1:4
  |
1 | if a and False:  # snapshot: expr-and-false
  |    ^^^^^^^^^^^
help: Replace with `False`
  |
  - if a and False:  # snapshot: expr-and-false
1 + if False:  # snapshot: expr-and-false
2 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM223]: Use `False` instead of `... and False`
 --> src/mdtest_snippet.py:4:4
  |
4 | if (a or b) and False:  # snapshot: expr-and-false
  |    ^^^^^^^^^^^^^^^^^^
help: Replace with `False`
  |
3 |
  - if (a or b) and False:  # snapshot: expr-and-false
4 + if False:  # snapshot: expr-and-false
5 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM223]: Use `False` instead of `... and False`
 --> src/mdtest_snippet.py:7:10
  |
7 | if a or (b and False):  # snapshot: expr-and-false
  |          ^^^^^^^^^^^
help: Replace with `False`
  |
6 |
  - if a or (b and False):  # snapshot: expr-and-false
7 + if a or (False):  # snapshot: expr-and-false
8 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

An `or` expression and an existing literal `False` are not reported.

<!-- fmt:off -->

```py
if a or False:
    pass

if False:
    pass

```

<!-- fmt:on -->

## Short-circuit operands and contexts

<!-- fmt:off -->

Ruff offers an unsafe fix for redundant `and` operands. In a value-producing expression,
Ruff preserves an unknown earlier operand. It removes truthy operands when a later
operand determines the result, and cuts off operands after one that is known to be
falsy.

```py



# snapshot: expr-and-false
a and "" and False  # SIM223

```

```snapshot
error[SIM223]: Use `""` instead of `"" and ...`
 --> src/mdtest_snippet.py:5:7
  |
5 | a and "" and False  # SIM223
  |       ^^^^^^^^^^^^
help: Replace with `""`
  |
4 | # snapshot: expr-and-false
  - a and "" and False  # SIM223
5 + a and ""  # SIM223
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and "foo" and False and "bar"  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
 --> src/mdtest_snippet.py:8:7
  |
8 | a and "foo" and False and "bar"  # SIM223
  |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
  |
7 | # snapshot: expr-and-false
  - a and "foo" and False and "bar"  # SIM223
8 + a and False  # SIM223
9 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and 0 and False  # SIM223

```

```snapshot
error[SIM223]: Use `0` instead of `0 and ...`
  --> src/mdtest_snippet.py:11:7
   |
11 | a and 0 and False  # SIM223
   |       ^^^^^^^^^^^
help: Replace with `0`
   |
10 | # snapshot: expr-and-false
   - a and 0 and False  # SIM223
11 + a and 0  # SIM223
12 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and 1 and False and 2  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:14:7
   |
14 | a and 1 and False and 2  # SIM223
   |       ^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
13 | # snapshot: expr-and-false
   - a and 1 and False and 2  # SIM223
14 + a and False  # SIM223
15 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and 0.0 and False  # SIM223

```

```snapshot
error[SIM223]: Use `0.0` instead of `0.0 and ...`
  --> src/mdtest_snippet.py:17:7
   |
17 | a and 0.0 and False  # SIM223
   |       ^^^^^^^^^^^^^
help: Replace with `0.0`
   |
16 | # snapshot: expr-and-false
   - a and 0.0 and False  # SIM223
17 + a and 0.0  # SIM223
18 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and 0.1 and False and 0.2  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:20:7
   |
20 | a and 0.1 and False and 0.2  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
19 | # snapshot: expr-and-false
   - a and 0.1 and False and 0.2  # SIM223
20 + a and False  # SIM223
21 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Lists and calls to `list` are handled according to whether their contents are known to
be empty or nonempty.

```py
# snapshot: expr-and-false
a and [] and False  # SIM223

```

```snapshot
error[SIM223]: Use `[]` instead of `[] and ...`
  --> src/mdtest_snippet.py:23:7
   |
23 | a and [] and False  # SIM223
   |       ^^^^^^^^^^^^
help: Replace with `[]`
   |
22 | # snapshot: expr-and-false
   - a and [] and False  # SIM223
23 + a and []  # SIM223
24 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and list([]) and False  # SIM223

```

```snapshot
error[SIM223]: Use `list([])` instead of `list([]) and ...`
  --> src/mdtest_snippet.py:26:7
   |
26 | a and list([]) and False  # SIM223
   |       ^^^^^^^^^^^^^^^^^^
help: Replace with `list([])`
   |
25 | # snapshot: expr-and-false
   - a and list([]) and False  # SIM223
26 + a and list([])  # SIM223
27 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and [1] and False and [2]  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:29:7
   |
29 | a and [1] and False and [2]  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
28 | # snapshot: expr-and-false
   - a and [1] and False and [2]  # SIM223
29 + a and False  # SIM223
30 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and list([1]) and False and list([2])  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:32:7
   |
32 | a and list([1]) and False and list([2])  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
31 | # snapshot: expr-and-false
   - a and list([1]) and False and list([2])  # SIM223
32 + a and False  # SIM223
33 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The same distinction applies to dictionaries and calls to `dict`.

```py
# snapshot: expr-and-false
a and {} and False  # SIM223

```

```snapshot
error[SIM223]: Use `{}` instead of `{} and ...`
  --> src/mdtest_snippet.py:35:7
   |
35 | a and {} and False  # SIM223
   |       ^^^^^^^^^^^^
help: Replace with `{}`
   |
34 | # snapshot: expr-and-false
   - a and {} and False  # SIM223
35 + a and {}  # SIM223
36 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and dict() and False  # SIM223

```

```snapshot
error[SIM223]: Use `dict()` instead of `dict() and ...`
  --> src/mdtest_snippet.py:38:7
   |
38 | a and dict() and False  # SIM223
   |       ^^^^^^^^^^^^^^^^
help: Replace with `dict()`
   |
37 | # snapshot: expr-and-false
   - a and dict() and False  # SIM223
38 + a and dict()  # SIM223
39 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and {1: 1} and False and {2: 2}  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:41:7
   |
41 | a and {1: 1} and False and {2: 2}  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
40 | # snapshot: expr-and-false
   - a and {1: 1} and False and {2: 2}  # SIM223
41 + a and False  # SIM223
42 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and dict({1: 1}) and False and dict({2: 2})  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:44:7
   |
44 | a and dict({1: 1}) and False and dict({2: 2})  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
43 | # snapshot: expr-and-false
   - a and dict({1: 1}) and False and dict({2: 2})  # SIM223
44 + a and False  # SIM223
45 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Empty and nonempty sets, including nested constructor calls, are recognized.

```py
# snapshot: expr-and-false
a and set() and False  # SIM223

```

```snapshot
error[SIM223]: Use `set()` instead of `set() and ...`
  --> src/mdtest_snippet.py:47:7
   |
47 | a and set() and False  # SIM223
   |       ^^^^^^^^^^^^^^^
help: Replace with `set()`
   |
46 | # snapshot: expr-and-false
   - a and set() and False  # SIM223
47 + a and set()  # SIM223
48 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and set(set()) and False  # SIM223

```

```snapshot
error[SIM223]: Use `set(set())` instead of `set(set()) and ...`
  --> src/mdtest_snippet.py:50:7
   |
50 | a and set(set()) and False  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^
help: Replace with `set(set())`
   |
49 | # snapshot: expr-and-false
   - a and set(set()) and False  # SIM223
50 + a and set(set())  # SIM223
51 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and {1} and False and {2}  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:53:7
   |
53 | a and {1} and False and {2}  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
52 | # snapshot: expr-and-false
   - a and {1} and False and {2}  # SIM223
53 + a and False  # SIM223
54 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and set({1}) and False and set({2})  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:56:7
   |
56 | a and set({1}) and False and set({2})  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
55 | # snapshot: expr-and-false
   - a and set({1}) and False and set({2})  # SIM223
56 + a and False  # SIM223
57 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Tuple literals and calls to `tuple` follow the same truthiness distinction.

```py
# snapshot: expr-and-false
a and () and False  # SIM223

```

```snapshot
error[SIM223]: Use `()` instead of `() and ...`
  --> src/mdtest_snippet.py:59:7
   |
59 | a and () and False  # SIM223
   |       ^^^^^^^^^^^^
help: Replace with `()`
   |
58 | # snapshot: expr-and-false
   - a and () and False  # SIM223
59 + a and ()  # SIM223
60 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and tuple(()) and False  # SIM223

```

```snapshot
error[SIM223]: Use `tuple(())` instead of `tuple(()) and ...`
  --> src/mdtest_snippet.py:62:7
   |
62 | a and tuple(()) and False  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^
help: Replace with `tuple(())`
   |
61 | # snapshot: expr-and-false
   - a and tuple(()) and False  # SIM223
62 + a and tuple(())  # SIM223
63 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and (1,) and False and (2,)  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:65:7
   |
65 | a and (1,) and False and (2,)  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
64 | # snapshot: expr-and-false
   - a and (1,) and False and (2,)  # SIM223
65 + a and False  # SIM223
66 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and tuple((1,)) and False and tuple((2,))  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:68:7
   |
68 | a and tuple((1,)) and False and tuple((2,))  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
67 | # snapshot: expr-and-false
   - a and tuple((1,)) and False and tuple((2,))  # SIM223
68 + a and False  # SIM223
69 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Ruff also recognizes empty and nonempty `frozenset` calls.

```py
# snapshot: expr-and-false
a and frozenset() and False  # SIM223

```

```snapshot
error[SIM223]: Use `frozenset()` instead of `frozenset() and ...`
  --> src/mdtest_snippet.py:71:7
   |
71 | a and frozenset() and False  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `frozenset()`
   |
70 | # snapshot: expr-and-false
   - a and frozenset() and False  # SIM223
71 + a and frozenset()  # SIM223
72 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and frozenset(frozenset()) and False  # SIM223

```

```snapshot
error[SIM223]: Use `frozenset(frozenset())` instead of `frozenset(frozenset()) and ...`
  --> src/mdtest_snippet.py:74:7
   |
74 | a and frozenset(frozenset()) and False  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `frozenset(frozenset())`
   |
73 | # snapshot: expr-and-false
   - a and frozenset(frozenset()) and False  # SIM223
74 + a and frozenset(frozenset())  # SIM223
75 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and frozenset({1}) and False and frozenset({2})  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:77:7
   |
77 | a and frozenset({1}) and False and frozenset({2})  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
76 | # snapshot: expr-and-false
   - a and frozenset({1}) and False and frozenset({2})  # SIM223
77 + a and False  # SIM223
78 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
a and frozenset(frozenset({1})) and False and frozenset(frozenset({2}))  # SIM223


```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:80:7
   |
80 | a and frozenset(frozenset({1})) and False and frozenset(frozenset({2}))  # SIM223
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
79 | # snapshot: expr-and-false
   - a and frozenset(frozenset({1})) and False and frozenset(frozenset({2}))  # SIM223
80 + a and False  # SIM223
81 |
   |
note: This is an unsafe fix and may change runtime behavior
```

When the expression is used as a boolean test, Ruff can simplify the whole tested
expression to `False`. Both independently editable expressions in one condition are
reported.

```py
# Inside test `a` is simplified.

# snapshot: expr-and-false
bool(a and [] and False and [])  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:86:6
   |
86 | bool(a and [] and False and [])  # SIM223
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
85 | # snapshot: expr-and-false
   - bool(a and [] and False and [])  # SIM223
86 + bool(False)  # SIM223
87 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
assert a and [] and False and []  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:89:8
   |
89 | assert a and [] and False and []  # SIM223
   |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
88 | # snapshot: expr-and-false
   - assert a and [] and False and []  # SIM223
89 + assert False  # SIM223
90 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
# snapshot: expr-and-false
if (a and [] and False and []) or (a and [] and False and []):  # SIM223
    pass

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:93:5
   |
93 | if (a and [] and False and []) or (a and [] and False and []):  # SIM223
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
92 | # snapshot: expr-and-false
   - if (a and [] and False and []) or (a and [] and False and []):  # SIM223
93 + if (False) or (a and [] and False and []):  # SIM223
94 |     pass
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:93:36
   |
93 | if (a and [] and False and []) or (a and [] and False and []):  # SIM223
   |                                    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
92 | # snapshot: expr-and-false
   - if (a and [] and False and []) or (a and [] and False and []):  # SIM223
93 + if (a and [] and False and []) or (False):  # SIM223
94 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
0 if a and [] and False and [] else 1  # SIM223

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
  --> src/mdtest_snippet.py:97:6
   |
97 | 0 if a and [] and False and [] else 1  # SIM223
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
   |
96 | # snapshot: expr-and-false
   - 0 if a and [] and False and [] else 1  # SIM223
97 + 0 if False else 1  # SIM223
98 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
while a and [] and False and []:  # SIM223
    pass

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
   --> src/mdtest_snippet.py:100:7
    |
100 | while a and [] and False and []:  # SIM223
    |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
    |
99  | # snapshot: expr-and-false
    - while a and [] and False and []:  # SIM223
100 + while False:  # SIM223
101 |     pass
    |
note: This is an unsafe fix and may change runtime behavior
```

Each filter in a comprehension is a boolean test. List, set, dictionary, and generator
comprehensions all receive the same treatment.

```py
[
    0
    for a in range(10)
    for b in range(10)
    # snapshot: expr-and-false
    if a and [] and False and []  # SIM223
    # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    if b and [] and False and []  # SIM223
]

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
   --> src/mdtest_snippet.py:108:8
    |
108 |     if a and [] and False and []  # SIM223
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
    |
107 |     # snapshot: expr-and-false
    -     if a and [] and False and []  # SIM223
108 +     if False  # SIM223
109 |     # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
{
    0
    for a in range(10)
    for b in range(10)
    # snapshot: expr-and-false
    if a and [] and False and []  # SIM223
    # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    if b and [] and False and []  # SIM223
}

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
   --> src/mdtest_snippet.py:118:8
    |
118 |     if a and [] and False and []  # SIM223
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
    |
117 |     # snapshot: expr-and-false
    -     if a and [] and False and []  # SIM223
118 +     if False  # SIM223
119 |     # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
{
    0: 0
    for a in range(10)
    for b in range(10)
    # snapshot: expr-and-false
    if a and [] and False and []  # SIM223
    # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    if b and [] and False and []  # SIM223
}

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
   --> src/mdtest_snippet.py:128:8
    |
128 |     if a and [] and False and []  # SIM223
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
    |
127 |     # snapshot: expr-and-false
    -     if a and [] and False and []  # SIM223
128 +     if False  # SIM223
129 |     # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
(
    0
    for a in range(10)
    for b in range(10)
    # snapshot: expr-and-false
    if a and [] and False and []  # SIM223
    # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    if b and [] and False and []  # SIM223
)

```

```snapshot
error[SIM223]: Use `False` instead of `... and False and ...`
   --> src/mdtest_snippet.py:138:8
    |
138 |     if a and [] and False and []  # SIM223
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `False`
    |
137 |     # snapshot: expr-and-false
    -     if a and [] and False and []  # SIM223
138 +     if False  # SIM223
139 |     # error: 8 [expr-and-false] "Use `False` instead of `... and False and ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

Outside a boolean test, Ruff keeps value-producing operands. A comparison operand or an
argument to a function is still a value-producing expression, even if its enclosing
statement is a condition.

```py
# Outside test `a` is not simplified.

# snapshot: expr-and-false
a and [] and False and []  # SIM223

```

```snapshot
error[SIM223]: Use `[]` instead of `[] and ...`
   --> src/mdtest_snippet.py:146:7
    |
146 | a and [] and False and []  # SIM223
    |       ^^^^^^^^^^^^^^^^^^^
help: Replace with `[]`
    |
145 | # snapshot: expr-and-false
    - a and [] and False and []  # SIM223
146 + a and []  # SIM223
147 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
if (a and [] and False and []) == (a and []):  # SIM223
    pass

```

```snapshot
error[SIM223]: Use `[]` instead of `[] and ...`
   --> src/mdtest_snippet.py:149:11
    |
149 | if (a and [] and False and []) == (a and []):  # SIM223
    |           ^^^^^^^^^^^^^^^^^^^
help: Replace with `[]`
    |
148 | # snapshot: expr-and-false
    - if (a and [] and False and []) == (a and []):  # SIM223
149 + if (a and []) == (a and []):  # SIM223
150 |     pass
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-and-false
if f(a and [] and False and []):  # SIM223
    pass

```

```snapshot
error[SIM223]: Use `[]` instead of `[] and ...`
   --> src/mdtest_snippet.py:153:12
    |
153 | if f(a and [] and False and []):  # SIM223
    |            ^^^^^^^^^^^^^^^^^^^
help: Replace with `[]`
    |
152 | # snapshot: expr-and-false
    - if f(a and [] and False and []):  # SIM223
153 + if f(a and []):  # SIM223
154 |     pass
    |
note: This is an unsafe fix and may change runtime behavior
```

Ruff recognizes an f-string whose parts are all known to be empty, but does not treat
unknown interpolations as empty.

```py
# Regression test for: https://github.com/astral-sh/ruff/issues/9479
print(f"{a}{b}" and "bar")
print(f"{a}{''}" and "bar")
```

```py
# snapshot: expr-and-false
print(f"{''}{''}" and "bar")
```

```snapshot
error[SIM223]: Use `f"{''}{''}"` instead of `f"{''}{''}" and ...`
   --> src/mdtest_snippet.py:160:7
    |
160 | print(f"{''}{''}" and "bar")
    |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{''}{''}"`
    |
159 | # snapshot: expr-and-false
    - print(f"{''}{''}" and "bar")
160 + print(f"{''}{''}")
161 | print(f"{1}{''}" and "bar")
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
print(f"{1}{''}" and "bar")


```

Quoted annotations are not evaluated as ordinary boolean expressions.

```py
# https://github.com/astral-sh/ruff/issues/7127
def f(a: "'' and 'b'"): ...


```

An empty string gives `tuple` a known empty input. Ruff does not make the same inference
for the other arguments shown here.

```py
# https://github.com/astral-sh/ruff/issues/21473
# snapshot: expr-and-false
tuple("") and False  # SIM223
```

```snapshot
error[SIM223]: Use `tuple("")` instead of `tuple("") and ...`
   --> src/mdtest_snippet.py:170:1
    |
170 | tuple("") and False  # SIM223
    | ^^^^^^^^^^^^^^^^^^^
help: Replace with `tuple("")`
    |
169 | # snapshot: expr-and-false
    - tuple("") and False  # SIM223
170 + tuple("")  # SIM223
171 | tuple(t"") and False  # OK
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
tuple(t"") and False  # OK
tuple(0) and False  # OK
tuple(1) and False  # OK
tuple(False) and False  # OK
tuple(None) and False  # OK
tuple(...) and False  # OK
tuple(lambda x: x) and False  # OK
tuple(x for x in range(0)) and False  # OK

```

<!-- fmt:on -->
