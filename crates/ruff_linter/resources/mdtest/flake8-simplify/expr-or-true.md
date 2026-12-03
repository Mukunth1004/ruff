# `expr-or-true` (`SIM222`)

```toml
target-version = "py315"
lint.select = ["SIM222"]
```

## Boolean literal operands

In a condition, an `or` expression ending in `True` can be replaced with `True`, including a nested expression. The fix is unsafe.

<!-- fmt:off -->

```py
if a or True:  # snapshot: expr-or-true
    pass

if (a or b) or True:  # snapshot: expr-or-true
    pass

if a or (b or True):  # snapshot: expr-or-true
    pass

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
 --> src/mdtest_snippet.py:1:4
  |
1 | if a or True:  # snapshot: expr-or-true
  |    ^^^^^^^^^
help: Replace with `True`
  |
  - if a or True:  # snapshot: expr-or-true
1 + if True:  # snapshot: expr-or-true
2 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM222]: Use `True` instead of `... or True`
 --> src/mdtest_snippet.py:4:4
  |
4 | if (a or b) or True:  # snapshot: expr-or-true
  |    ^^^^^^^^^^^^^^^^
help: Replace with `True`
  |
3 |
  - if (a or b) or True:  # snapshot: expr-or-true
4 + if True:  # snapshot: expr-or-true
5 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM222]: Use `True` instead of `... or True`
 --> src/mdtest_snippet.py:7:10
  |
7 | if a or (b or True):  # snapshot: expr-or-true
  |          ^^^^^^^^^
help: Replace with `True`
  |
6 |
  - if a or (b or True):  # snapshot: expr-or-true
7 + if a or (True):  # snapshot: expr-or-true
8 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

An `and` expression and an existing literal `True` are not reported.

<!-- fmt:off -->

```py
if a and True:  # OK
    pass

if True:  # OK
    pass

```

<!-- fmt:on -->

## Short-circuit operands and contexts

<!-- fmt:off -->

An earlier call may have side effects, so Ruff does not remove it merely because `True`
follows it.

```py


def validate(self, value):
    return json.loads(value) or True  # OK


```

In a value-producing expression, Ruff preserves an unknown earlier operand. It removes
empty or false operands when a later operand determines the result, and cuts off
operands after one that is known to be truthy.

```py


# snapshot: expr-or-true
a or "" or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:10:6
   |
10 | a or "" or True  # SIM222
   |      ^^^^^^^^^^
help: Replace with `True`
   |
9  | # snapshot: expr-or-true
   - a or "" or True  # SIM222
10 + a or True  # SIM222
11 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or "foo" or True or "bar"  # SIM222

```

```snapshot
error[SIM222]: Use `"foo"` instead of `"foo" or ...`
  --> src/mdtest_snippet.py:13:6
   |
13 | a or "foo" or True or "bar"  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"foo"`
   |
12 | # snapshot: expr-or-true
   - a or "foo" or True or "bar"  # SIM222
13 + a or "foo"  # SIM222
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or 0 or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:16:6
   |
16 | a or 0 or True  # SIM222
   |      ^^^^^^^^^
help: Replace with `True`
   |
15 | # snapshot: expr-or-true
   - a or 0 or True  # SIM222
16 + a or True  # SIM222
17 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or 1 or True or 2  # SIM222

```

```snapshot
error[SIM222]: Use `1` instead of `1 or ...`
  --> src/mdtest_snippet.py:19:6
   |
19 | a or 1 or True or 2  # SIM222
   |      ^^^^^^^^^^^^^^
help: Replace with `1`
   |
18 | # snapshot: expr-or-true
   - a or 1 or True or 2  # SIM222
19 + a or 1  # SIM222
20 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or 0.0 or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:22:6
   |
22 | a or 0.0 or True  # SIM222
   |      ^^^^^^^^^^^
help: Replace with `True`
   |
21 | # snapshot: expr-or-true
   - a or 0.0 or True  # SIM222
22 + a or True  # SIM222
23 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or 0.1 or True or 0.2  # SIM222

```

```snapshot
error[SIM222]: Use `0.1` instead of `0.1 or ...`
  --> src/mdtest_snippet.py:25:6
   |
25 | a or 0.1 or True or 0.2  # SIM222
   |      ^^^^^^^^^^^^^^^^^^
help: Replace with `0.1`
   |
24 | # snapshot: expr-or-true
   - a or 0.1 or True or 0.2  # SIM222
25 + a or 0.1  # SIM222
26 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Lists and calls to `list` are handled according to whether their contents are known to
be empty or nonempty.

```py
# snapshot: expr-or-true
a or [] or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:28:6
   |
28 | a or [] or True  # SIM222
   |      ^^^^^^^^^^
help: Replace with `True`
   |
27 | # snapshot: expr-or-true
   - a or [] or True  # SIM222
28 + a or True  # SIM222
29 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or list([]) or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:31:6
   |
31 | a or list([]) or True  # SIM222
   |      ^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
30 | # snapshot: expr-or-true
   - a or list([]) or True  # SIM222
31 + a or True  # SIM222
32 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or [1] or True or [2]  # SIM222

```

```snapshot
error[SIM222]: Use `[1]` instead of `[1] or ...`
  --> src/mdtest_snippet.py:34:6
   |
34 | a or [1] or True or [2]  # SIM222
   |      ^^^^^^^^^^^^^^^^^^
help: Replace with `[1]`
   |
33 | # snapshot: expr-or-true
   - a or [1] or True or [2]  # SIM222
34 + a or [1]  # SIM222
35 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or list([1]) or True or list([2])  # SIM222

```

```snapshot
error[SIM222]: Use `list([1])` instead of `list([1]) or ...`
  --> src/mdtest_snippet.py:37:6
   |
37 | a or list([1]) or True or list([2])  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `list([1])`
   |
36 | # snapshot: expr-or-true
   - a or list([1]) or True or list([2])  # SIM222
37 + a or list([1])  # SIM222
38 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The same distinction applies to dictionaries and calls to `dict`.

```py
# snapshot: expr-or-true
a or {} or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:40:6
   |
40 | a or {} or True  # SIM222
   |      ^^^^^^^^^^
help: Replace with `True`
   |
39 | # snapshot: expr-or-true
   - a or {} or True  # SIM222
40 + a or True  # SIM222
41 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or dict() or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:43:6
   |
43 | a or dict() or True  # SIM222
   |      ^^^^^^^^^^^^^^
help: Replace with `True`
   |
42 | # snapshot: expr-or-true
   - a or dict() or True  # SIM222
43 + a or True  # SIM222
44 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or {1: 1} or True or {2: 2}  # SIM222

```

```snapshot
error[SIM222]: Use `{1: 1}` instead of `{1: 1} or ...`
  --> src/mdtest_snippet.py:46:6
   |
46 | a or {1: 1} or True or {2: 2}  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `{1: 1}`
   |
45 | # snapshot: expr-or-true
   - a or {1: 1} or True or {2: 2}  # SIM222
46 + a or {1: 1}  # SIM222
47 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or dict({1: 1}) or True or dict({2: 2})  # SIM222

```

```snapshot
error[SIM222]: Use `dict({1: 1})` instead of `dict({1: 1}) or ...`
  --> src/mdtest_snippet.py:49:6
   |
49 | a or dict({1: 1}) or True or dict({2: 2})  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict({1: 1})`
   |
48 | # snapshot: expr-or-true
   - a or dict({1: 1}) or True or dict({2: 2})  # SIM222
49 + a or dict({1: 1})  # SIM222
50 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Empty and nonempty sets, including nested constructor calls, are recognized.

```py
# snapshot: expr-or-true
a or set() or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:52:6
   |
52 | a or set() or True  # SIM222
   |      ^^^^^^^^^^^^^
help: Replace with `True`
   |
51 | # snapshot: expr-or-true
   - a or set() or True  # SIM222
52 + a or True  # SIM222
53 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or set(set()) or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:55:6
   |
55 | a or set(set()) or True  # SIM222
   |      ^^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
54 | # snapshot: expr-or-true
   - a or set(set()) or True  # SIM222
55 + a or True  # SIM222
56 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or {1} or True or {2}  # SIM222

```

```snapshot
error[SIM222]: Use `{1}` instead of `{1} or ...`
  --> src/mdtest_snippet.py:58:6
   |
58 | a or {1} or True or {2}  # SIM222
   |      ^^^^^^^^^^^^^^^^^^
help: Replace with `{1}`
   |
57 | # snapshot: expr-or-true
   - a or {1} or True or {2}  # SIM222
58 + a or {1}  # SIM222
59 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or set({1}) or True or set({2})  # SIM222

```

```snapshot
error[SIM222]: Use `set({1})` instead of `set({1}) or ...`
  --> src/mdtest_snippet.py:61:6
   |
61 | a or set({1}) or True or set({2})  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `set({1})`
   |
60 | # snapshot: expr-or-true
   - a or set({1}) or True or set({2})  # SIM222
61 + a or set({1})  # SIM222
62 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Tuple literals and calls to `tuple` follow the same truthiness distinction.

```py
# snapshot: expr-or-true
a or () or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:64:6
   |
64 | a or () or True  # SIM222
   |      ^^^^^^^^^^
help: Replace with `True`
   |
63 | # snapshot: expr-or-true
   - a or () or True  # SIM222
64 + a or True  # SIM222
65 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or tuple(()) or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:67:6
   |
67 | a or tuple(()) or True  # SIM222
   |      ^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
66 | # snapshot: expr-or-true
   - a or tuple(()) or True  # SIM222
67 + a or True  # SIM222
68 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or (1,) or True or (2,)  # SIM222

```

```snapshot
error[SIM222]: Use `(1,)` instead of `(1,) or ...`
  --> src/mdtest_snippet.py:70:6
   |
70 | a or (1,) or True or (2,)  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^
help: Replace with `(1,)`
   |
69 | # snapshot: expr-or-true
   - a or (1,) or True or (2,)  # SIM222
70 + a or (1,)  # SIM222
71 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or tuple((1,)) or True or tuple((2,))  # SIM222

```

```snapshot
error[SIM222]: Use `tuple((1,))` instead of `tuple((1,)) or ...`
  --> src/mdtest_snippet.py:73:6
   |
73 | a or tuple((1,)) or True or tuple((2,))  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `tuple((1,))`
   |
72 | # snapshot: expr-or-true
   - a or tuple((1,)) or True or tuple((2,))  # SIM222
73 + a or tuple((1,))  # SIM222
74 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Ruff also recognizes empty and nonempty `frozenset` calls.

```py
# snapshot: expr-or-true
a or frozenset() or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:76:6
   |
76 | a or frozenset() or True  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
75 | # snapshot: expr-or-true
   - a or frozenset() or True  # SIM222
76 + a or True  # SIM222
77 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or frozenset(frozenset()) or True  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
  --> src/mdtest_snippet.py:79:6
   |
79 | a or frozenset(frozenset()) or True  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
78 | # snapshot: expr-or-true
   - a or frozenset(frozenset()) or True  # SIM222
79 + a or True  # SIM222
80 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or frozenset({1}) or True or frozenset({2})  # SIM222

```

```snapshot
error[SIM222]: Use `frozenset({1})` instead of `frozenset({1}) or ...`
  --> src/mdtest_snippet.py:82:6
   |
82 | a or frozenset({1}) or True or frozenset({2})  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `frozenset({1})`
   |
81 | # snapshot: expr-or-true
   - a or frozenset({1}) or True or frozenset({2})  # SIM222
82 + a or frozenset({1})  # SIM222
83 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
a or frozenset(frozenset({1})) or True or frozenset(frozenset({2}))  # SIM222


```

```snapshot
error[SIM222]: Use `frozenset(frozenset({1}))` instead of `frozenset(frozenset({1})) or ...`
  --> src/mdtest_snippet.py:85:6
   |
85 | a or frozenset(frozenset({1})) or True or frozenset(frozenset({2}))  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `frozenset(frozenset({1}))`
   |
84 | # snapshot: expr-or-true
   - a or frozenset(frozenset({1})) or True or frozenset(frozenset({2}))  # SIM222
85 + a or frozenset(frozenset({1}))  # SIM222
86 |
   |
note: This is an unsafe fix and may change runtime behavior
```

When the expression is used as a boolean test, Ruff can simplify the whole tested
expression to `True`. Both independently editable expressions in one condition are
reported.

```py
# Inside test `a` is simplified.

# snapshot: expr-or-true
bool(a or [1] or True or [2])  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
  --> src/mdtest_snippet.py:91:6
   |
91 | bool(a or [1] or True or [2])  # SIM222
   |      ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
90 | # snapshot: expr-or-true
   - bool(a or [1] or True or [2])  # SIM222
91 + bool(True)  # SIM222
92 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
assert a or [1] or True or [2]  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
  --> src/mdtest_snippet.py:94:8
   |
94 | assert a or [1] or True or [2]  # SIM222
   |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
93 | # snapshot: expr-or-true
   - assert a or [1] or True or [2]  # SIM222
94 + assert True  # SIM222
95 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
# snapshot: expr-or-true
if (a or [1] or True or [2]) and (a or [1] or True or [2]):  # SIM222
    pass

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
  --> src/mdtest_snippet.py:98:5
   |
98 | if (a or [1] or True or [2]) and (a or [1] or True or [2]):  # SIM222
   |     ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
97 | # snapshot: expr-or-true
   - if (a or [1] or True or [2]) and (a or [1] or True or [2]):  # SIM222
98 + if (True) and (a or [1] or True or [2]):  # SIM222
99 |     pass
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM222]: Use `True` instead of `... or True or ...`
  --> src/mdtest_snippet.py:98:35
   |
98 | if (a or [1] or True or [2]) and (a or [1] or True or [2]):  # SIM222
   |                                   ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
   |
97 | # snapshot: expr-or-true
   - if (a or [1] or True or [2]) and (a or [1] or True or [2]):  # SIM222
98 + if (a or [1] or True or [2]) and (True):  # SIM222
99 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
0 if a or [1] or True or [2] else 1  # SIM222

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
   --> src/mdtest_snippet.py:102:6
    |
102 | 0 if a or [1] or True or [2] else 1  # SIM222
    |      ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
    |
101 | # snapshot: expr-or-true
    - 0 if a or [1] or True or [2] else 1  # SIM222
102 + 0 if True else 1  # SIM222
103 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
while a or [1] or True or [2]:  # SIM222
    pass

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
   --> src/mdtest_snippet.py:105:7
    |
105 | while a or [1] or True or [2]:  # SIM222
    |       ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
    |
104 | # snapshot: expr-or-true
    - while a or [1] or True or [2]:  # SIM222
105 + while True:  # SIM222
106 |     pass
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
    # snapshot: expr-or-true
    if a or [1] or True or [2]  # SIM222
    # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    if b or [1] or True or [2]  # SIM222
]

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
   --> src/mdtest_snippet.py:113:8
    |
113 |     if a or [1] or True or [2]  # SIM222
    |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
    |
112 |     # snapshot: expr-or-true
    -     if a or [1] or True or [2]  # SIM222
113 +     if True  # SIM222
114 |     # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
{
    0
    for a in range(10)
    for b in range(10)
    # snapshot: expr-or-true
    if a or [1] or True or [2]  # SIM222
    # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    if b or [1] or True or [2]  # SIM222
}

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
   --> src/mdtest_snippet.py:123:8
    |
123 |     if a or [1] or True or [2]  # SIM222
    |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
    |
122 |     # snapshot: expr-or-true
    -     if a or [1] or True or [2]  # SIM222
123 +     if True  # SIM222
124 |     # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
{
    0: 0
    for a in range(10)
    for b in range(10)
    # snapshot: expr-or-true
    if a or [1] or True or [2]  # SIM222
    # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    if b or [1] or True or [2]  # SIM222
}

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
   --> src/mdtest_snippet.py:133:8
    |
133 |     if a or [1] or True or [2]  # SIM222
    |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
    |
132 |     # snapshot: expr-or-true
    -     if a or [1] or True or [2]  # SIM222
133 +     if True  # SIM222
134 |     # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
(
    0
    for a in range(10)
    for b in range(10)
    # snapshot: expr-or-true
    if a or [1] or True or [2]  # SIM222
    # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    if b or [1] or True or [2]  # SIM222
)

```

```snapshot
error[SIM222]: Use `True` instead of `... or True or ...`
   --> src/mdtest_snippet.py:143:8
    |
143 |     if a or [1] or True or [2]  # SIM222
    |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `True`
    |
142 |     # snapshot: expr-or-true
    -     if a or [1] or True or [2]  # SIM222
143 +     if True  # SIM222
144 |     # error: 8 [expr-or-true] "Use `True` instead of `... or True or ...`"
    |
note: This is an unsafe fix and may change runtime behavior
```

Outside a boolean test, Ruff keeps value-producing operands. A comparison operand or an
argument to a function is still a value-producing expression, even if its enclosing
statement is a condition.

```py
# Outside test `a` is not simplified.


# snapshot: expr-or-true
if (a or [1] or True or [2]) == (a or [1]):  # SIM222
    pass

```

```snapshot
error[SIM222]: Use `[1]` instead of `[1] or ...`
   --> src/mdtest_snippet.py:152:10
    |
152 | if (a or [1] or True or [2]) == (a or [1]):  # SIM222
    |          ^^^^^^^^^^^^^^^^^^
help: Replace with `[1]`
    |
151 | # snapshot: expr-or-true
    - if (a or [1] or True or [2]) == (a or [1]):  # SIM222
152 + if (a or [1]) == (a or [1]):  # SIM222
153 |     pass
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
if f(a or [1] or True or [2]):  # SIM222
    pass

```

```snapshot
error[SIM222]: Use `[1]` instead of `[1] or ...`
   --> src/mdtest_snippet.py:156:11
    |
156 | if f(a or [1] or True or [2]):  # SIM222
    |           ^^^^^^^^^^^^^^^^^^
help: Replace with `[1]`
    |
155 | # snapshot: expr-or-true
    - if f(a or [1] or True or [2]):  # SIM222
156 + if f(a or [1]):  # SIM222
157 |     pass
    |
note: This is an unsafe fix and may change runtime behavior
```

A tuple in a return annotation is truthy, including when the annotation has surrounding
parentheses.

```py
# Regression test for: https://github.com/astral-sh/ruff/issues/7099
# snapshot: expr-or-true
def secondToTime(s0: int) -> (int, int, int) or str:
    m, s = divmod(s0, 60)


```

```snapshot
error[SIM222]: Use `(int, int, int)` instead of `(int, int, int) or ...`
   --> src/mdtest_snippet.py:161:30
    |
161 | def secondToTime(s0: int) -> (int, int, int) or str:
    |                              ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `(int, int, int)`
    |
160 | # snapshot: expr-or-true
    - def secondToTime(s0: int) -> (int, int, int) or str:
161 + def secondToTime(s0: int) -> (int, int, int):
162 |     m, s = divmod(s0, 60)
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
def secondToTime(s0: int) -> ((int, int, int) or str):
    m, s = divmod(s0, 60)


```

```snapshot
error[SIM222]: Use `(int, int, int)` instead of `(int, int, int) or ...`
   --> src/mdtest_snippet.py:166:31
    |
166 | def secondToTime(s0: int) -> ((int, int, int) or str):
    |                               ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `(int, int, int)`
    |
165 | # snapshot: expr-or-true
    - def secondToTime(s0: int) -> ((int, int, int) or str):
166 + def secondToTime(s0: int) -> ((int, int, int)):
167 |     m, s = divmod(s0, 60)
    |
note: This is an unsafe fix and may change runtime behavior
```

An f-string is known to be truthy when Ruff can determine that at least one part is
nonempty. Unknown interpolations alone do not establish that.

```py
# Regression test for: https://github.com/astral-sh/ruff/issues/9479
print(f"{a}{b}" or "bar")
print(f"{a}{''}" or "bar")
```

```py
# snapshot: expr-or-true
print(f"{''}{''}" or "bar")
```

```snapshot
error[SIM222]: Use `"bar"` instead of `... or "bar"`
   --> src/mdtest_snippet.py:174:7
    |
174 | print(f"{''}{''}" or "bar")
    |       ^^^^^^^^^^^^^^^^^^^^
help: Replace with `"bar"`
    |
173 | # snapshot: expr-or-true
    - print(f"{''}{''}" or "bar")
174 + print("bar")
175 | # snapshot: expr-or-true
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
print(f"{1}{''}" or "bar")


```

```snapshot
error[SIM222]: Use `f"{1}{''}"` instead of `f"{1}{''}" or ...`
   --> src/mdtest_snippet.py:176:7
    |
176 | print(f"{1}{''}" or "bar")
    |       ^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{1}{''}"`
    |
175 | # snapshot: expr-or-true
    - print(f"{1}{''}" or "bar")
176 + print(f"{1}{''}")
177 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Unpacking may produce an empty collection, so these fallback expressions are not
reported.

```py
# Regression test for: https://github.com/astral-sh/ruff/issues/14237
for x in [*a] or [None]:
    pass

for x in {*a} or [None]:
    pass

for x in (*a,) or [None]:
    pass

for x in {**a} or [None]:
    pass

for x in [*a, *b] or [None]:
    pass

for x in {*a, *b} or [None]:
    pass

for x in (*a, *b) or [None]:
    pass

for x in {**a, **b} or [None]:
    pass


```

Quoted annotations are not evaluated as ordinary boolean expressions.

```py
# https://github.com/astral-sh/ruff/issues/7127
def f(a: "'b' or 'c'"): ...

```

Bytes interpolations, debug expressions, lambdas, and generator expressions have their
own known-truthiness cases.

```py
# https://github.com/astral-sh/ruff/issues/20703
# snapshot: expr-or-true
print(f"{b''}" or "bar")  # SIM222
```

```snapshot
error[SIM222]: Use `f"{b''}"` instead of `f"{b''}" or ...`
   --> src/mdtest_snippet.py:210:7
    |
210 | print(f"{b''}" or "bar")  # SIM222
    |       ^^^^^^^^^^^^^^^^^
help: Replace with `f"{b''}"`
    |
209 | # snapshot: expr-or-true
    - print(f"{b''}" or "bar")  # SIM222
210 + print(f"{b''}")  # SIM222
211 | x = 1
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
x = 1
```

```py
# snapshot: expr-or-true
print(f"{x=}" or "bar")  # SIM222
```

```snapshot
error[SIM222]: Use `f"{x=}"` instead of `f"{x=}" or ...`
   --> src/mdtest_snippet.py:213:7
    |
213 | print(f"{x=}" or "bar")  # SIM222
    |       ^^^^^^^^^^^^^^^^
help: Replace with `f"{x=}"`
    |
212 | # snapshot: expr-or-true
    - print(f"{x=}" or "bar")  # SIM222
213 + print(f"{x=}")  # SIM222
214 | # snapshot: expr-or-true
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
(lambda: 1) or True  # SIM222
```

```snapshot
error[SIM222]: Use `lambda: 1` instead of `lambda: 1 or ...`
   --> src/mdtest_snippet.py:215:1
    |
215 | (lambda: 1) or True  # SIM222
    | ^^^^^^^^^^^^^^^^^^^
help: Replace with `lambda: 1`
    |
214 | # snapshot: expr-or-true
    - (lambda: 1) or True  # SIM222
215 + lambda: 1  # SIM222
216 | # snapshot: expr-or-true
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: expr-or-true
(i for i in range(1)) or "bar"  # SIM222

```

```snapshot
error[SIM222]: Use `(i for i in range(1))` instead of `(i for i in range(1)) or ...`
   --> src/mdtest_snippet.py:217:1
    |
217 | (i for i in range(1)) or "bar"  # SIM222
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `(i for i in range(1))`
    |
216 | # snapshot: expr-or-true
    - (i for i in range(1)) or "bar"  # SIM222
217 + (i for i in range(1))  # SIM222
218 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Constructing a tuple from a comprehension or generator does not establish that it
contains any items.

```py
# https://github.com/astral-sh/ruff/issues/21136
def get_items():
    return tuple(item for item in Item.objects.all()) or None  # OK


def get_items_list():
    return tuple([item for item in items]) or None  # OK


def get_items_set():
    return tuple({item for item in items}) or None  # OK


```

An empty string gives `tuple` a known empty input. Ruff does not make the same inference
for the other arguments shown here.

```py
# https://github.com/astral-sh/ruff/issues/21473
# snapshot: expr-or-true
tuple("") or True  # SIM222
```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
   --> src/mdtest_snippet.py:234:1
    |
234 | tuple("") or True  # SIM222
    | ^^^^^^^^^^^^^^^^^
help: Replace with `True`
    |
233 | # snapshot: expr-or-true
    - tuple("") or True  # SIM222
234 + True  # SIM222
235 | tuple(t"") or True  # OK
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
tuple(t"") or True  # OK
tuple(0) or True  # OK
tuple(1) or True  # OK
tuple(False) or True  # OK
tuple(None) or True  # OK
tuple(...) or True  # OK
tuple(lambda x: x) or True  # OK
tuple(x for x in range(0)) or True  # OK

```

A nonempty literal part makes an f-string truthy, but an empty concatenated part and
potentially empty formatted values do not.

```py
# An f-string is guaranteed non-empty if any element is non-empty, even if others are indeterminate
# snapshot: expr-or-true
print(f"{x}abc" or "bar")  # SIM222
```

```snapshot
error[SIM222]: Use `f"{x}abc"` instead of `f"{x}abc" or ...`
   --> src/mdtest_snippet.py:246:7
    |
246 | print(f"{x}abc" or "bar")  # SIM222
    |       ^^^^^^^^^^^^^^^^^^
help: Replace with `f"{x}abc"`
    |
245 | # snapshot: expr-or-true
    - print(f"{x}abc" or "bar")  # SIM222
246 + print(f"{x}abc")  # SIM222
247 | # An empty f-string part in an implicit concatenation guarantees nothing
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# An empty f-string part in an implicit concatenation guarantees nothing
print(f"" f"{x}" or "bar")  # OK

# Regression test for: https://github.com/astral-sh/ruff/issues/21048
print(f"{'x':.0}" or "bar")  # OK
print(f"{x > y}" or "bar")  # OK

```

<!-- fmt:on -->
