# `outdated-version-block` (`UP036`)

```toml
target-version = "py315"
lint.select = ["UP036"]
```

## Target-version comparisons

<!-- fmt:off -->

```py
import sys

```

Ruff reports a version check made obsolete by the configured minimum Python version and offers an
unsafe fix. For an always-false check with an `else`, the fix replaces the conditional with the
`else` body.

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0):
    print("py2")
else:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
 --> src/mdtest_snippet.py:4:4
  |
4 | if sys.version_info < (3,0):
  |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
  |
3 | # snapshot: outdated-version-block
  - if sys.version_info < (3,0):
  -     print("py2")
  - else:
  -     print("py3")
4 + print("py3")
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Nested statements and inline suites retain the surviving branch.

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0):
    if True:
        print("py2!")
    else:
        print("???")
else:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:10:4
   |
10 | if sys.version_info < (3,0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
9  | # snapshot: outdated-version-block
   - if sys.version_info < (3,0):
   -     if True:
   -         print("py2!")
   -     else:
   -         print("???")
   - else:
   -     print("py3")
10 + print("py3")
11 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0): print("PY2!")
else: print("PY3!")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:19:4
   |
19 | if sys.version_info < (3,0): print("PY2!")
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
18 | # snapshot: outdated-version-block
   - if sys.version_info < (3,0): print("PY2!")
   - else: print("PY3!")
19 + print("PY3!")
20 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info < (3,0):
        print("PY2")
    else:
        print("PY3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:24:8
   |
24 |     if sys.version_info < (3,0):
   |        ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
23 |     # snapshot: outdated-version-block
   -     if sys.version_info < (3,0):
   -         print("PY2")
   -     else:
   -         print("PY3")
24 +     print("PY3")
25 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0): print(1 if True else 3)
else:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:30:4
   |
30 | if sys.version_info < (3,0): print(1 if True else 3)
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
29 | # snapshot: outdated-version-block
   - if sys.version_info < (3,0): print(1 if True else 3)
   - else:
   -     print("py3")
30 + print("py3")
31 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Definitions in the surviving branch remain in their original scope.

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0):
    def f():
        print("py2")
else:
    def f():
        print("py3")
        print("This the next")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:35:4
   |
35 | if sys.version_info < (3,0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
34 | # snapshot: outdated-version-block
   - if sys.version_info < (3,0):
   -     def f():
   -         print("py2")
   - else:
   -     def f():
   -         print("py3")
   -         print("This the next")
35 + def f():
36 +     print("py3")
37 +     print("This the next")
38 |
   |
note: This is an unsafe fix and may change runtime behavior
```

An always-true condition keeps its body and removes the other branch.

```py
# snapshot: outdated-version-block
if sys.version_info > (3,0):
    print("py3")
else:
    print("py2")


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:44:4
   |
44 | if sys.version_info > (3,0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
43 | # snapshot: outdated-version-block
   - if sys.version_info > (3,0):
   -     print("py3")
   - else:
   -     print("py2")
44 + print("py3")
45 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
x = 1

```

The unsafe fix leaves a trailing comment in place even when it removes the branch the comment
appeared in.

```py
# snapshot: outdated-version-block
if sys.version_info > (3,0):
    print("py3")
else:
    print("py2")
    # ohai

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:53:4
   |
53 | if sys.version_info > (3,0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
52 | # snapshot: outdated-version-block
   - if sys.version_info > (3,0):
   -     print("py3")
   - else:
   -     print("py2")
53 + print("py3")
54 |     # ohai
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
x = 1

```

```py
# snapshot: outdated-version-block
if sys.version_info > (3,0): print("py3")
else: print("py2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:62:4
   |
62 | if sys.version_info > (3,0): print("py3")
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
61 | # snapshot: outdated-version-block
   - if sys.version_info > (3,0): print("py3")
   - else: print("py2")
62 + print("py3")
63 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Major-only version tuples and nested conditionals follow the same target-version comparison.

```py
# snapshot: outdated-version-block
if sys.version_info > (3,):
    print("py3")
else:
    print("py2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:66:4
   |
66 | if sys.version_info > (3,):
   |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
65 | # snapshot: outdated-version-block
   - if sys.version_info > (3,):
   -     print("py3")
   - else:
   -     print("py2")
66 + print("py3")
67 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info > (3,):
        print("py3")
    else:
        print("py2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:73:8
   |
73 |     if sys.version_info > (3,):
   |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
72 |     # snapshot: outdated-version-block
   -     if sys.version_info > (3,):
   -         print("py3")
   -     else:
   -         print("py2")
73 +     print("py3")
74 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,):
    print("py2")
else:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:79:4
   |
79 | if sys.version_info < (3,):
   |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
78 | # snapshot: outdated-version-block
   - if sys.version_info < (3,):
   -     print("py2")
   - else:
   -     print("py3")
79 + print("py3")
80 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The rewrite preserves generators and class members inside their surviving scopes.

```py
def f():
    # snapshot: outdated-version-block
    if sys.version_info < (3,0):
        try:
            yield
        finally:
            pass
    else:
        yield


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:86:8
   |
86 |     if sys.version_info < (3,0):
   |        ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
85 |     # snapshot: outdated-version-block
   -     if sys.version_info < (3,0):
   -         try:
   -             yield
   -         finally:
   -             pass
   -     else:
   -         yield
86 +     yield
87 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
class C:
    def g():
        pass

    # snapshot: outdated-version-block
    if sys.version_info < (3,0):
        def f(py2):
            pass
    else:
        def f(py3):
            pass

    def h():
        pass

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:100:8
    |
100 |     if sys.version_info < (3,0):
    |        ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
99  |     # snapshot: outdated-version-block
    -     if sys.version_info < (3,0):
    -         def f(py2):
    -             pass
    -     else:
    -         def f(py3):
    -             pass
100 +     def f(py3):
101 +         pass
102 |
    |
note: This is an unsafe fix and may change runtime behavior
```

When removing a nested conditional, Ruff keeps unrelated surrounding statements and comments.

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info < (3,0):
        2
    else:
        3

    # comment

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:112:8
    |
112 |     if sys.version_info < (3,0):
    |        ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
111 |     # snapshot: outdated-version-block
    -     if sys.version_info < (3,0):
    -         2
    -     else:
    -         3
112 +     3
113 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0):
    def f():
        print("py2")
    def g():
        print("py2")
else:
    def f():
        print("py3")
    def g():
        print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:120:4
    |
120 | if sys.version_info < (3,0):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
119 | # snapshot: outdated-version-block
    - if sys.version_info < (3,0):
    -     def f():
    -         print("py2")
    -     def g():
    -         print("py2")
    - else:
    -     def f():
    -         print("py3")
    -     def g():
    -         print("py3")
120 + def f():
121 +     print("py3")
122 + def g():
123 +     print("py3")
124 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info > (3,):
        print(3)
    # comment
    print(2+3)

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:133:8
    |
133 |     if sys.version_info > (3,):
    |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
132 |     # snapshot: outdated-version-block
    -     if sys.version_info > (3,):
    -         print(3)
133 +     print(3)
134 |     # comment
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info > (3,): print(3)

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:140:8
    |
140 |     if sys.version_info > (3,): print(3)
    |        ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
139 |     # snapshot: outdated-version-block
    -     if sys.version_info > (3,): print(3)
140 +     print(3)
141 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # error: 8 [outdated-version-block] "Version block is outdated for minimum Python version"
    if sys.version_info > (3,):
        print(3)


```

Multiline list contents retain their original indentation when a surviving branch is unindented.

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info <= (3, 0):
        expected_error = []
    else:
        expected_error = [
"<stdin>:1:5: Generator expression must be parenthesized",
"max(1 for i in range(10), key=lambda x: x+1)",
"    ^",
        ]


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:150:8
    |
150 |     if sys.version_info <= (3, 0):
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
149 |     # snapshot: outdated-version-block
    -     if sys.version_info <= (3, 0):
    -         expected_error = []
    -     else:
    -         expected_error = [
150 +     expected_error = [
151 | "<stdin>:1:5: Generator expression must be parenthesized",
152 | "max(1 for i in range(10), key=lambda x: x+1)",
153 | "    ^",
    -         ]
154 +     ]
155 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info <= (3, 0):
    expected_error = []
else:
    expected_error = [
"<stdin>:1:5: Generator expression must be parenthesized",
"max(1 for i in range(10), key=lambda x: x+1)",
"    ^",
    ]


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:161:4
    |
161 | if sys.version_info <= (3, 0):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
160 | # snapshot: outdated-version-block
    - if sys.version_info <= (3, 0):
    -     expected_error = []
    - else:
    -     expected_error = [
161 + expected_error = [
162 | "<stdin>:1:5: Generator expression must be parenthesized",
163 | "max(1 for i in range(10), key=lambda x: x+1)",
164 | "    ^",
    -     ]
165 + ]
166 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Multiline strings and explicit continuations retain their original token layout in the unsafe
rewrite.

```py
# snapshot: outdated-version-block
if sys.version_info > (3,0):
    """this
is valid"""

    """the indentation on
    this line is significant"""

    "this is" \
    "allowed too"

    ("so is"
     "this for some reason")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:172:4
    |
172 | if sys.version_info > (3,0):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
171 | # snapshot: outdated-version-block
    - if sys.version_info > (3,0):
    -     """this
172 + """this
173 | is valid"""
174 |
    -     """the indentation on
175 + """the indentation on
176 |     this line is significant"""
177 |
    -     "this is" \
178 + "this is" \
179 |     "allowed too"
180 |
    -     ("so is"
    -      "this for some reason")
181 + ("so is"
182 +  "this for some reason")
183 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A continuation can also follow the assignment operator.

```py
# snapshot: outdated-version-block
if sys.version_info > (3, 0): expected_error = \
    []

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:186:4
    |
186 | if sys.version_info > (3, 0): expected_error = \
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
185 | # snapshot: outdated-version-block
    - if sys.version_info > (3, 0): expected_error = \
186 + expected_error = \
187 |     []
    |
note: This is an unsafe fix and may change runtime behavior
```

A one-line assignment can be retained when its guard is always true.

```py
# snapshot: outdated-version-block
if sys.version_info > (3, 0): expected_error = []

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:190:4
    |
190 | if sys.version_info > (3, 0): expected_error = []
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
189 | # snapshot: outdated-version-block
    - if sys.version_info > (3, 0): expected_error = []
190 + expected_error = []
191 |
    |
note: This is an unsafe fix and may change runtime behavior
```

The continuation can follow the condition or appear in a nested one-line suite.

```py
# snapshot: outdated-version-block
if sys.version_info > (3, 0): \
    expected_error = []

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:193:4
    |
193 | if sys.version_info > (3, 0): \
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
192 | # snapshot: outdated-version-block
    - if sys.version_info > (3, 0): \
    -     expected_error = []
193 + expected_error = []
194 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info > (3, 0): expected_error = \
    []

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:198:8
    |
198 |     if sys.version_info > (3, 0): expected_error = \
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
197 |     # snapshot: outdated-version-block
    -     if sys.version_info > (3, 0): expected_error = \
198 +     expected_error = \
199 |     []
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info > (3, 0): expected_error = []

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:203:8
    |
203 |     if sys.version_info > (3, 0): expected_error = []
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
202 |     # snapshot: outdated-version-block
    -     if sys.version_info > (3, 0): expected_error = []
203 +     expected_error = []
204 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A nested guard with a continued body is unindented without changing the continuation.

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info > (3, 0): \
    expected_error = []

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:207:8
    |
207 |     if sys.version_info > (3, 0): \
    |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
206 |     # snapshot: outdated-version-block
    -     if sys.version_info > (3, 0): \
207 |     expected_error = []
    |
note: This is an unsafe fix and may change runtime behavior
```

Minor-version bounds are compared with the configured minimum; invalid integer components are
reported without an automatic fix.

```py
# snapshot: outdated-version-block
if sys.version_info < (3,13):
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:211:4
    |
211 | if sys.version_info < (3,13):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
210 | # snapshot: outdated-version-block
    - if sys.version_info < (3,13):
    -     print("py3")
211 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info <= (3,13):
    print("py3")


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:215:4
    |
215 | if sys.version_info <= (3,13):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
214 | # snapshot: outdated-version-block
    - if sys.version_info <= (3,13):
    -     print("py3")
215 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info == 10000000:
    print("py3")

```

```snapshot
error[UP036]: Version specifier is invalid
   --> src/mdtest_snippet.py:220:24
    |
220 | if sys.version_info == 10000000:
    |                        ^^^^^^^^
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,10000000):
    print("py3")

```

```snapshot
error[UP036]: Version specifier is invalid
   --> src/mdtest_snippet.py:224:23
    |
224 | if sys.version_info < (3,10000000):
    |                       ^^^^^^^^^^^^
```

```py
# snapshot: outdated-version-block
if sys.version_info <= (3,10000000):
    print("py3")

```

```snapshot
error[UP036]: Version specifier is invalid
   --> src/mdtest_snippet.py:228:24
    |
228 | if sys.version_info <= (3,10000000):
    |                        ^^^^^^^^^^^^
```

```py
# snapshot: outdated-version-block
if sys.version_info > (3,13):
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:232:4
    |
232 | if sys.version_info > (3,13):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
231 | # snapshot: outdated-version-block
    - if sys.version_info > (3,13):
    -     print("py3")
232 + print("py3")
233 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info >= (3,13):
    print("py3")

# Slices on `sys.version_info` should be treated equivalently.
```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:236:4
    |
236 | if sys.version_info >= (3,13):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
235 | # snapshot: outdated-version-block
    - if sys.version_info >= (3,13):
    -     print("py3")
236 + print("py3")
237 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Slices of `sys.version_info` are recognized, while comparisons that still depend on the runtime
version remain unchanged.

```py
# snapshot: outdated-version-block
if sys.version_info[:2] >= (3,0):
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:241:4
    |
241 | if sys.version_info[:2] >= (3,0):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
240 | # snapshot: outdated-version-block
    - if sys.version_info[:2] >= (3,0):
    -     print("py3")
241 + print("py3")
242 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[:3] >= (3,0):
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:245:4
    |
245 | if sys.version_info[:3] >= (3,0):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
244 | # snapshot: outdated-version-block
    - if sys.version_info[:3] >= (3,0):
    -     print("py3")
245 + print("py3")
246 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
if sys.version_info[:2] > (3,15):
    print("py3")

```

```py
if sys.version_info[:3] > (3,15):
    print("py3")

```

Backslash continuations inside string and f-string tokens are preserved when the body is
unindented.

```py
# snapshot: outdated-version-block
if sys.version_info > (3,0):
    f"this is\
    allowed too"

    f"""the indentation on
    this line is significant"""

    "this is\
    allowed too"

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:255:4
    |
255 | if sys.version_info > (3,0):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
254 | # snapshot: outdated-version-block
    - if sys.version_info > (3,0):
    -     f"this is\
255 + f"this is\
256 |     allowed too"
257 |
    -     f"""the indentation on
258 + f"""the indentation on
259 |     this line is significant"""
260 |
    -     "this is\
261 + "this is\
262 |     allowed too"
    |
note: This is an unsafe fix and may change runtime behavior
```

Indexing the major version supports equality and ordering comparisons against Python 2 and Python
3\.

```py
# snapshot: outdated-version-block
if sys.version_info[0] == 3:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:266:4
    |
266 | if sys.version_info[0] == 3:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
265 | # snapshot: outdated-version-block
    - if sys.version_info[0] == 3:
    -     print("py3")
266 + print("py3")
267 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] <= 3:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:270:4
    |
270 | if sys.version_info[0] <= 3:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
269 | # snapshot: outdated-version-block
    - if sys.version_info[0] <= 3:
    -     print("py3")
270 + print("py3")
271 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] < 3:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:274:4
    |
274 | if sys.version_info[0] < 3:
    |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
273 | # snapshot: outdated-version-block
    - if sys.version_info[0] < 3:
    -     print("py3")
274 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] >= 3:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:278:4
    |
278 | if sys.version_info[0] >= 3:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
277 | # snapshot: outdated-version-block
    - if sys.version_info[0] >= 3:
    -     print("py3")
278 + print("py3")
279 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] > 3:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:282:4
    |
282 | if sys.version_info[0] > 3:
    |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
281 | # snapshot: outdated-version-block
    - if sys.version_info[0] > 3:
    -     print("py3")
282 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] == 2:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:286:4
    |
286 | if sys.version_info[0] == 2:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
285 | # snapshot: outdated-version-block
    - if sys.version_info[0] == 2:
    -     print("py3")
286 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] <= 2:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:290:4
    |
290 | if sys.version_info[0] <= 2:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
289 | # snapshot: outdated-version-block
    - if sys.version_info[0] <= 2:
    -     print("py3")
290 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] < 2:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:294:4
    |
294 | if sys.version_info[0] < 2:
    |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
293 | # snapshot: outdated-version-block
    - if sys.version_info[0] < 2:
    -     print("py3")
294 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] >= 2:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:298:4
    |
298 | if sys.version_info[0] >= 2:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
297 | # snapshot: outdated-version-block
    - if sys.version_info[0] >= 2:
    -     print("py3")
298 + print("py3")
299 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info[0] > 2:
    print("py3")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:302:4
    |
302 | if sys.version_info[0] > 2:
    |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
301 | # snapshot: outdated-version-block
    - if sys.version_info[0] > 2:
    -     print("py3")
302 + print("py3")
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Integer, tuple, and elif guards

<!-- fmt:off -->

```py
import sys

```

Ruff interprets an integer compared with `version_info` as a major-version check. This can differ
from Python’s tuple-like comparison semantics, which is one reason the fix is unsafe.

```py
# snapshot: outdated-version-block
if sys.version_info == 2:
    2
else:
    3

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
 --> src/mdtest_snippet.py:4:4
  |
4 | if sys.version_info == 2:
  |    ^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
  |
3 | # snapshot: outdated-version-block
  - if sys.version_info == 2:
  -     2
  - else:
  -     3
4 + 3
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,):
    2
else:
    3

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:10:4
   |
10 | if sys.version_info < (3,):
   |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
9  | # snapshot: outdated-version-block
   - if sys.version_info < (3,):
   -     2
   - else:
   -     3
10 + 3
11 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0):
    2
else:
    3

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:16:4
   |
16 | if sys.version_info < (3,0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
15 | # snapshot: outdated-version-block
   - if sys.version_info < (3,0):
   -     2
   - else:
   -     3
16 + 3
17 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info == 3:
    3
else:
    2

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:22:4
   |
22 | if sys.version_info == 3:
   |    ^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
21 | # snapshot: outdated-version-block
   - if sys.version_info == 3:
   -     3
   - else:
   -     2
22 + 3
23 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info > (3,):
    3
else:
    2

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:28:4
   |
28 | if sys.version_info > (3,):
   |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
27 | # snapshot: outdated-version-block
   - if sys.version_info > (3,):
   -     3
   - else:
   -     2
28 + 3
29 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info >= (3,):
    3
else:
    2

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:34:4
   |
34 | if sys.version_info >= (3,):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
33 | # snapshot: outdated-version-block
   - if sys.version_info >= (3,):
   -     3
   - else:
   -     2
34 + 3
35 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A directly imported `version_info` is recognized as well.

```py
from sys import version_info

```

```py
# snapshot: outdated-version-block
if version_info > (3,):
    3
else:
    2

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:42:4
   |
42 | if version_info > (3,):
   |    ^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
41 | # snapshot: outdated-version-block
   - if version_info > (3,):
   -     3
   - else:
   -     2
42 + 3
43 |
   |
note: This is an unsafe fix and may change runtime behavior
```

An outdated `elif` is removed, or becomes the final `else` when its condition is always true.

```py
if True:
    print(1)
# snapshot: outdated-version-block
elif sys.version_info < (3,0):
    print(2)
else:
    print(3)

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:50:6
   |
50 | elif sys.version_info < (3,0):
   |      ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
49 | # snapshot: outdated-version-block
   - elif sys.version_info < (3,0):
   -     print(2)
50 | else:
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    print(1)
# snapshot: outdated-version-block
elif sys.version_info > (3,):
    print(3)
else:
    print(2)

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:58:6
   |
58 | elif sys.version_info > (3,):
   |      ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
57 | # snapshot: outdated-version-block
   - elif sys.version_info > (3,):
58 + else:
59 |     print(3)
   - else:
   -     print(2)
60 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    print(1)
# snapshot: outdated-version-block
elif sys.version_info > (3,):
    print(3)

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:66:6
   |
66 | elif sys.version_info > (3,):
   |      ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
65 | # snapshot: outdated-version-block
   - elif sys.version_info > (3,):
66 + else:
67 |     print(3)
   |
note: This is an unsafe fix and may change runtime behavior
```

The same rewrite applies inside a function while preserving its indentation.

```py
def f():
    if True:
        print(1)
    # snapshot: outdated-version-block
    elif sys.version_info > (3,):
        print(3)



```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:73:10
   |
73 |     elif sys.version_info > (3,):
   |          ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
72 |     # snapshot: outdated-version-block
   -     elif sys.version_info > (3,):
73 +     else:
74 |         print(3)
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Direct imports and branch deletion

<!-- fmt:off -->

```py
import sys
```

```py
from sys import version_info

```

Both qualified and directly imported version checks use the configured minimum Python version.

```py
# snapshot: outdated-version-block
if sys.version_info > (3, 5):
    3+6
else:
    3-5

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
 --> src/mdtest_snippet.py:5:4
  |
5 | if sys.version_info > (3, 5):
  |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
  |
4 | # snapshot: outdated-version-block
  - if sys.version_info > (3, 5):
  -     3+6
  - else:
  -     3-5
5 + 3+6
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if version_info > (3, 5):
    3+6
else:
    3-5

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:11:4
   |
11 | if version_info > (3, 5):
   |    ^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
10 | # snapshot: outdated-version-block
   - if version_info > (3, 5):
   -     3+6
   - else:
   -     3-5
11 + 3+6
12 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info >= (3,6):
    3+6
else:
    3-5

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:17:4
   |
17 | if sys.version_info >= (3,6):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
16 | # snapshot: outdated-version-block
   - if sys.version_info >= (3,6):
   -     3+6
   - else:
   -     3-5
17 + 3+6
18 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if version_info >= (3,6):
    3+6
else:
    3-5

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:23:4
   |
23 | if version_info >= (3,6):
   |    ^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
22 | # snapshot: outdated-version-block
   - if version_info >= (3,6):
   -     3+6
   - else:
   -     3-5
23 + 3+6
24 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Different comparison operators and tuple spacing retain their original expression ranges and
rewrite the corresponding branch.

```py
# snapshot: outdated-version-block
if sys.version_info < (3,6):
    3-5
else:
    3+6

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:29:4
   |
29 | if sys.version_info < (3,6):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
28 | # snapshot: outdated-version-block
   - if sys.version_info < (3,6):
   -     3-5
   - else:
   -     3+6
29 + 3+6
30 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info <= (3,5):
    3-5
else:
    3+6

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:35:4
   |
35 | if sys.version_info <= (3,5):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
34 | # snapshot: outdated-version-block
   - if sys.version_info <= (3,5):
   -     3-5
   - else:
   -     3+6
35 + 3+6
36 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info <= (3, 5):
    3-5
else:
    3+6

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:41:4
   |
41 | if sys.version_info <= (3, 5):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
40 | # snapshot: outdated-version-block
   - if sys.version_info <= (3, 5):
   -     3-5
   - else:
   -     3+6
41 + 3+6
42 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A standalone outdated guard can be deleted; removing the only nested statement inserts `pass`.

```py
# snapshot: outdated-version-block
if sys.version_info >= (3, 5):
    pass

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:47:4
   |
47 | if sys.version_info >= (3, 5):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
46 | # snapshot: outdated-version-block
   - if sys.version_info >= (3, 5):
   -     pass
47 + pass
48 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0):
    pass

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:51:4
   |
51 | if sys.version_info < (3,0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
50 | # snapshot: outdated-version-block
   - if sys.version_info < (3,0):
   -     pass
51 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info < (3,0):
        pass

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:56:8
   |
56 |     if sys.version_info < (3,0):
   |        ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
55 |     # snapshot: outdated-version-block
   -     if sys.version_info < (3,0):
   -         pass
56 +     pass
57 |
   |
note: This is an unsafe fix and may change runtime behavior
```

When an `elif` follows, the rewrite either makes it the initial `if` or keeps the branch known to
be true.

```py
# snapshot: outdated-version-block
if sys.version_info < (3,0):
    pass
elif False:
    pass

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:60:4
   |
60 | if sys.version_info < (3,0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
59 | # snapshot: outdated-version-block
   - if sys.version_info < (3,0):
   -     pass
   - elif False:
60 + if False:
61 |     pass
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info > (3,):
    pass
elif False:
    pass

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:66:4
   |
66 | if sys.version_info > (3,):
   |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
65 | # snapshot: outdated-version-block
   - if sys.version_info > (3,):
   -     pass
   - elif False:
   -     pass
66 + pass
67 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A comparison against a string is outside the supported numeric version forms.

```py
if sys.version_info[0] > "2":
    3
else:
    2

```

<!-- fmt:on -->

## Unusual branch formatting

<!-- fmt:off -->

```py
import sys

```

The branch rewrite preserves inline suites, nested indentation, and unusually spaced headers.

```py
# snapshot: outdated-version-block
if            sys.version_info < (3,0):
    print("py2")
    for item in range(10):
        print(f"PY2-{item}")
else                                :
    print("py3")
    for item in range(10):
        print(f"PY3-{item}")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
 --> src/mdtest_snippet.py:4:15
  |
4 | if            sys.version_info < (3,0):
  |               ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
  |
3 | # snapshot: outdated-version-block
  - if            sys.version_info < (3,0):
  -     print("py2")
  -     for item in range(10):
  -         print(f"PY2-{item}")
  - else                                :
  -     print("py3")
  -     for item in range(10):
  -         print(f"PY3-{item}")
4 + print("py3")
5 + for item in range(10):
6 +     print(f"PY3-{item}")
7 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
if False:
    # snapshot: outdated-version-block
    if            sys.version_info < (3,0):
        print("py2")
        for item in range(10):
            print(f"PY2-{item}")
    else                                :
        print("py3")
        for item in range(10):
            print(f"PY3-{item}")


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:15:19
   |
15 |     if            sys.version_info < (3,0):
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
14 |     # snapshot: outdated-version-block
   -     if            sys.version_info < (3,0):
   -         print("py2")
   -         for item in range(10):
   -             print(f"PY2-{item}")
   -     else                                :
   -         print("py3")
   -         for item in range(10):
   -             print(f"PY3-{item}")
15 +     print("py3")
16 +     for item in range(10):
17 +         print(f"PY3-{item}")
18 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if            sys.version_info < (3,0): print("PY2!")
else                               : print("PY3!")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:26:15
   |
26 | if            sys.version_info < (3,0): print("PY2!")
   |               ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
25 | # snapshot: outdated-version-block
   - if            sys.version_info < (3,0): print("PY2!")
   - else                               : print("PY3!")
26 + print("PY3!")
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Nested branch chains

<!-- fmt:off -->

```py
import sys

```

Removing the only statement in an enclosing suite inserts `pass`.

```py
if True:
    # snapshot: outdated-version-block
    if sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
 --> src/mdtest_snippet.py:5:8
  |
5 |     if sys.version_info < (3, 3):
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
  |
4 |     # snapshot: outdated-version-block
  -     if sys.version_info < (3, 3):
  -         cmd = [sys.executable, "-m", "test.regrtest"]
5 +     pass
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

An outdated `elif` can be removed from a chain, including before a later `elif` or `else`.

```py
if True:
    if foo:
        print()
    # snapshot: outdated-version-block
    elif sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:13:10
   |
13 |     elif sys.version_info < (3, 3):
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
12 |     # snapshot: outdated-version-block
   -     elif sys.version_info < (3, 3):
   -         cmd = [sys.executable, "-m", "test.regrtest"]
13 +     
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Multiple conditionals in the same enclosing suite retain their separate branch ranges and edits.

```py
if True:
    if foo:
        print()
    # snapshot: outdated-version-block
    elif sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]
    elif foo:
        cmd = [sys.executable, "-m", "test", "-j0"]

    if foo:
        print()
    # error: 10 [outdated-version-block] "Version block is outdated for minimum Python version"
    elif sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]

    # snapshot: outdated-version-block
    if sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]

    if foo:
        print()
    # snapshot: outdated-version-block
    elif sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]
    else:
        cmd = [sys.executable, "-m", "test", "-j0"]

    # snapshot: outdated-version-block
    if sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]
    else:
        cmd = [sys.executable, "-m", "test", "-j0"]

    # snapshot: outdated-version-block
    if sys.version_info < (3, 3):
        cmd = [sys.executable, "-m", "test.regrtest"]
    elif foo:
        cmd = [sys.executable, "-m", "test", "-j0"]

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:20:10
   |
20 |     elif sys.version_info < (3, 3):
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
19 |     # snapshot: outdated-version-block
   -     elif sys.version_info < (3, 3):
   -         cmd = [sys.executable, "-m", "test.regrtest"]
20 |     elif foo:
   |
note: This is an unsafe fix and may change runtime behavior


error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:32:8
   |
32 |     if sys.version_info < (3, 3):
   |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
31 |     # snapshot: outdated-version-block
   -     if sys.version_info < (3, 3):
   -         cmd = [sys.executable, "-m", "test.regrtest"]
32 |
   |
note: This is an unsafe fix and may change runtime behavior


error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:38:10
   |
38 |     elif sys.version_info < (3, 3):
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
37 |     # snapshot: outdated-version-block
   -     elif sys.version_info < (3, 3):
   -         cmd = [sys.executable, "-m", "test.regrtest"]
38 |     else:
   |
note: This is an unsafe fix and may change runtime behavior


error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:44:8
   |
44 |     if sys.version_info < (3, 3):
   |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
43 |     # snapshot: outdated-version-block
   -     if sys.version_info < (3, 3):
   -         cmd = [sys.executable, "-m", "test.regrtest"]
   -     else:
   -         cmd = [sys.executable, "-m", "test", "-j0"]
44 +     cmd = [sys.executable, "-m", "test", "-j0"]
45 |
   |
note: This is an unsafe fix and may change runtime behavior


error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:50:8
   |
50 |     if sys.version_info < (3, 3):
   |        ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
49 |     # snapshot: outdated-version-block
   -     if sys.version_info < (3, 3):
   -         cmd = [sys.executable, "-m", "test.regrtest"]
   -     elif foo:
50 +     if foo:
51 |         cmd = [sys.executable, "-m", "test", "-j0"]
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Micro-version bounds and major attributes

<!-- fmt:off -->

```py
import sys

```

An always-false branch drops its nested function. When the function is in the surviving `else`, the
fix preserves and unindents it.

```py
# snapshot: outdated-version-block
if sys.version_info < (3, 8):

    def a():
        if b:
            print(1)
        elif c:
            print(2)
        return None

else:
    pass


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
 --> src/mdtest_snippet.py:4:4
  |
4 | if sys.version_info < (3, 8):
  |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
  |
3 | # snapshot: outdated-version-block
  - if sys.version_info < (3, 8):
  -
  -     def a():
  -         if b:
  -             print(1)
  -         elif c:
  -             print(2)
  -         return None
  -
  - else:
  -     pass
4 + pass
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
import sys

```

```py
# snapshot: outdated-version-block
if sys.version_info < (3, 8):
    pass

else:

    def a():
        if b:
            print(1)
        elif c:
            print(2)
        else:
            print(3)
        return None


```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:20:4
   |
20 | if sys.version_info < (3, 8):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
19 | # snapshot: outdated-version-block
   - if sys.version_info < (3, 8):
   -     pass
   -
   - else:
   -
   -     def a():
   -         if b:
   -             print(1)
   -         elif c:
   -             print(2)
   -         else:
   -             print(3)
   -         return None
20 + def a():
21 +     if b:
22 +         print(1)
23 +     elif c:
24 +         print(2)
25 +     else:
26 +         print(3)
27 +     return None
28 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Micro-version comparisons are recognized when the entire tuple establishes an outdated bound
([#16082](https://github.com/astral-sh/ruff/issues/16082)).

```py
# snapshot: outdated-version-block
if sys.version_info < (3, 12, 0):
    print()

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:36:4
   |
36 | if sys.version_info < (3, 12, 0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
35 | # snapshot: outdated-version-block
   - if sys.version_info < (3, 12, 0):
   -     print()
36 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info <= (3, 12, 0):
    print()

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:40:4
   |
40 | if sys.version_info <= (3, 12, 0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
39 | # snapshot: outdated-version-block
   - if sys.version_info <= (3, 12, 0):
   -     print()
40 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3, 12, 11):
    print()

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:44:4
   |
44 | if sys.version_info < (3, 12, 11):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
43 | # snapshot: outdated-version-block
   - if sys.version_info < (3, 12, 11):
   -     print()
44 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3, 13, 0):
    print()

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:48:4
   |
48 | if sys.version_info < (3, 13, 0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
47 | # snapshot: outdated-version-block
   - if sys.version_info < (3, 13, 0):
   -     print()
48 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A micro-version component outside the supported range is invalid and is reported without a fix.

```py
# snapshot: outdated-version-block
if sys.version_info <= (3, 13, 100000):
    print()


```

```snapshot
error[UP036]: Version specifier is invalid
  --> src/mdtest_snippet.py:52:24
   |
52 | if sys.version_info <= (3, 13, 100000):
   |                        ^^^^^^^^^^^^^^^
```

An unknown or noninteger micro-version component prevents a diagnosis.

```py
if sys.version_info <= (3, 13, foo):
    print()

```

```py
if sys.version_info <= (3, 13, 'final'):
    print()

```

Python 3.13 bounds are outdated for the configured Python 3.15 target; checks against Python 3.15
micro-versions can still vary at runtime.

```py
# snapshot: outdated-version-block
if sys.version_info <= (3, 13, 0):
    print()

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:63:4
   |
63 | if sys.version_info <= (3, 13, 0):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
62 | # snapshot: outdated-version-block
   - if sys.version_info <= (3, 13, 0):
   -     print()
63 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info < (3, 13, 37):
    print()

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:67:4
   |
67 | if sys.version_info < (3, 13, 37):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
66 | # snapshot: outdated-version-block
   - if sys.version_info < (3, 13, 37):
   -     print()
67 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info <= (3, 13, 37):
    print()

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:71:4
   |
71 | if sys.version_info <= (3, 13, 37):
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
70 | # snapshot: outdated-version-block
   - if sys.version_info <= (3, 13, 37):
   -     print()
71 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
if sys.version_info <= (3, 15, 0):
    print()

```

```py
if sys.version_info <= (3, 15, 15):
    print()


```

The `major` attribute supports the same integer comparisons as indexing the version tuple
([#18165](https://github.com/astral-sh/ruff/issues/18165)).

```py
# snapshot: outdated-version-block
if sys.version_info.major >= 3:
    print("3")
else:
    print("2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:82:4
   |
82 | if sys.version_info.major >= 3:
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
81 | # snapshot: outdated-version-block
   - if sys.version_info.major >= 3:
   -     print("3")
   - else:
   -     print("2")
82 + print("3")
83 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info.major > 3:
    print("3")
else:
    print("2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:88:4
   |
88 | if sys.version_info.major > 3:
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
87 | # snapshot: outdated-version-block
   - if sys.version_info.major > 3:
   -     print("3")
   - else:
   -     print("2")
88 + print("2")
89 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info.major <= 3:
    print("3")
else:
    print("2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
  --> src/mdtest_snippet.py:94:4
   |
94 | if sys.version_info.major <= 3:
   |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
   |
93 | # snapshot: outdated-version-block
   - if sys.version_info.major <= 3:
   -     print("3")
   - else:
   -     print("2")
94 + print("3")
95 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info.major < 3:
    print("3")
else:
    print("2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:100:4
    |
100 | if sys.version_info.major < 3:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
99  | # snapshot: outdated-version-block
    - if sys.version_info.major < 3:
    -     print("3")
    - else:
    -     print("2")
100 + print("2")
101 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: outdated-version-block
if sys.version_info.major == 3:
    print("3")
else:
    print("2")

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:106:4
    |
106 | if sys.version_info.major == 3:
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
105 | # snapshot: outdated-version-block
    - if sys.version_info.major == 3:
    -     print("3")
    - else:
    -     print("2")
106 + print("3")
107 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Ruff ignores subscripts on `major`. It still offers an unsafe rewrite when `major` is compared
with a tuple, even though that comparison raises `TypeError` at runtime.

```py
if sys.version_info.major[1] > 3:
    print(3)
else:
    print(2)

```

```py
# snapshot: outdated-version-block
if sys.version_info.major > (3, 13):
    print(3)
else:
    print(2)

```

```snapshot
error[UP036]: Version block is outdated for minimum Python version
   --> src/mdtest_snippet.py:117:4
    |
117 | if sys.version_info.major > (3, 13):
    |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove outdated version block
    |
116 | # snapshot: outdated-version-block
    - if sys.version_info.major > (3, 13):
    -     print(3)
    - else:
    -     print(2)
117 + print(3)
118 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
if sys.version_info.major[:2] > (3, 13):
    print(3)
else:
    print(2)

```

<!-- fmt:on -->
