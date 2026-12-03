# `unnecessary-cast-to-int` (`RUF046`)

```toml
target-version = "py315"
lint.select = ["RUF046"]
```

## Integer cast results

<!-- fmt:off -->

The examples use one inferred integer, one inferred float, and functions from `math`.

```py
import math


inferred_int = 1
inferred_float = 1.


```

Casts around built-ins known to return integers are unnecessary and can be removed safely.

```py

# snapshot: unnecessary-cast-to-int
int(id())
# snapshot: unnecessary-cast-to-int
int(len([]))
# snapshot: unnecessary-cast-to-int
int(ord(foo))
# snapshot: unnecessary-cast-to-int
int(hash(foo, bar))
# snapshot: unnecessary-cast-to-int
int(int(''))

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:10:1
   |
10 | int(id())
   | ^^^^^^^^^
help: Remove unnecessary `int` call
   |
9  | # snapshot: unnecessary-cast-to-int
   - int(id())
10 + id()
11 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:12:1
   |
12 | int(len([]))
   | ^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
11 | # snapshot: unnecessary-cast-to-int
   - int(len([]))
12 + len([])
13 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:14:1
   |
14 | int(ord(foo))
   | ^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
13 | # snapshot: unnecessary-cast-to-int
   - int(ord(foo))
14 + ord(foo)
15 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:16:1
   |
16 | int(hash(foo, bar))
   | ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
15 | # snapshot: unnecessary-cast-to-int
   - int(hash(foo, bar))
16 + hash(foo, bar)
17 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:18:1
   |
18 | int(int(''))
   | ^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
17 | # snapshot: unnecessary-cast-to-int
   - int(int(''))
18 + int('')
19 |
   |
```

The integer-returning `math` functions have the same safe removal.

```py
# snapshot: unnecessary-cast-to-int
int(math.comb())
# snapshot: unnecessary-cast-to-int
int(math.factorial())
# snapshot: unnecessary-cast-to-int
int(math.gcd())
# snapshot: unnecessary-cast-to-int
int(math.lcm())
# snapshot: unnecessary-cast-to-int
int(math.isqrt())
# snapshot: unnecessary-cast-to-int
int(math.perm())

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:21:1
   |
21 | int(math.comb())
   | ^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
20 | # snapshot: unnecessary-cast-to-int
   - int(math.comb())
21 + math.comb()
22 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:23:1
   |
23 | int(math.factorial())
   | ^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
22 | # snapshot: unnecessary-cast-to-int
   - int(math.factorial())
23 + math.factorial()
24 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:25:1
   |
25 | int(math.gcd())
   | ^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
24 | # snapshot: unnecessary-cast-to-int
   - int(math.gcd())
25 + math.gcd()
26 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:27:1
   |
27 | int(math.lcm())
   | ^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
26 | # snapshot: unnecessary-cast-to-int
   - int(math.lcm())
27 + math.lcm()
28 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:29:1
   |
29 | int(math.isqrt())
   | ^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
28 | # snapshot: unnecessary-cast-to-int
   - int(math.isqrt())
29 + math.isqrt()
30 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:31:1
   |
31 | int(math.perm())
   | ^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
30 | # snapshot: unnecessary-cast-to-int
   - int(math.perm())
31 + math.perm()
32 |
   |
```

`round` returns an integer for these literal inputs and optional digit arguments.

```py
# snapshot: unnecessary-cast-to-int
int(round(1, 0))
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(round(1, 10))

# snapshot: unnecessary-cast-to-int
int(round(1))
# snapshot: unnecessary-cast-to-int
int(round(1, None))

# snapshot: unnecessary-cast-to-int
int(round(1.))
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(round(1., None))
```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:34:1
   |
34 | int(round(1, 0))
   | ^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
33 | # snapshot: unnecessary-cast-to-int
   - int(round(1, 0))
34 + round(1, 0)
35 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:39:1
   |
39 | int(round(1))
   | ^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
38 | # snapshot: unnecessary-cast-to-int
   - int(round(1))
39 + round(1)
40 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:41:1
   |
41 | int(round(1, None))
   | ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
40 | # snapshot: unnecessary-cast-to-int
   - int(round(1, None))
41 + round(1, None)
42 |
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:44:1
   |
44 | int(round(1.))
   | ^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
43 | # snapshot: unnecessary-cast-to-int
   - int(round(1.))
44 + round(1.)
45 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
   |
```

Integer literals, an assignment expression, and integer unary operations retain their original
values after removing the cast.

```py

# snapshot: unnecessary-cast-to-int
int(1)
# snapshot: unnecessary-cast-to-int
int(v := 1)
# snapshot: unnecessary-cast-to-int
int(~1)
# snapshot: unnecessary-cast-to-int
int(-1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(+1)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:49:1
   |
49 | int(1)
   | ^^^^^^
help: Remove unnecessary `int` call
   |
48 | # snapshot: unnecessary-cast-to-int
   - int(1)
49 + 1
50 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:51:1
   |
51 | int(v := 1)
   | ^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
50 | # snapshot: unnecessary-cast-to-int
   - int(v := 1)
51 + (v := 1)
52 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:53:1
   |
53 | int(~1)
   | ^^^^^^^
help: Remove unnecessary `int` call
   |
52 | # snapshot: unnecessary-cast-to-int
   - int(~1)
53 + ~1
54 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:55:1
   |
55 | int(-1)
   | ^^^^^^^
help: Remove unnecessary `int` call
   |
54 | # snapshot: unnecessary-cast-to-int
   - int(-1)
55 + -1
56 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
   |
```

Integer arithmetic, shifts, and bitwise operations also produce integers.

```py
# snapshot: unnecessary-cast-to-int
int(1 + 1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(1 - 1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(1 * 1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(1 % 1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(1 ** 1)
# snapshot: unnecessary-cast-to-int
int(1 << 1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(1 >> 1)
# snapshot: unnecessary-cast-to-int
int(1 | 1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(1 ^ 1)
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(1 & 1)
# snapshot: unnecessary-cast-to-int
int(1 // 1)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:60:1
   |
60 | int(1 + 1)
   | ^^^^^^^^^^
help: Remove unnecessary `int` call
   |
59 | # snapshot: unnecessary-cast-to-int
   - int(1 + 1)
60 + 1 + 1
61 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:70:1
   |
70 | int(1 << 1)
   | ^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
69 | # snapshot: unnecessary-cast-to-int
   - int(1 << 1)
70 + 1 << 1
71 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:74:1
   |
74 | int(1 | 1)
   | ^^^^^^^^^^
help: Remove unnecessary `int` call
   |
73 | # snapshot: unnecessary-cast-to-int
   - int(1 | 1)
74 + 1 | 1
75 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:80:1
   |
80 | int(1 // 1)
   | ^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
79 | # snapshot: unnecessary-cast-to-int
   - int(1 // 1)
80 + 1 // 1
81 |
   |
```

Conditional and boolean expressions can be known integers, and a nested arithmetic expression
remains correctly grouped.

```py
# snapshot: unnecessary-cast-to-int
int(1 if ... else 2)

# snapshot: unnecessary-cast-to-int
int(1 and 0)
# snapshot: unnecessary-cast-to-int
int(0 or -1)


# snapshot: unnecessary-cast-to-int
if int(1 + 2) * 3:
    ...


```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:83:1
   |
83 | int(1 if ... else 2)
   | ^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
82 | # snapshot: unnecessary-cast-to-int
   - int(1 if ... else 2)
83 + 1 if ... else 2
84 |
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:86:1
   |
86 | int(1 and 0)
   | ^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
85 | # snapshot: unnecessary-cast-to-int
   - int(1 and 0)
86 + 1 and 0
87 | # snapshot: unnecessary-cast-to-int
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:88:1
   |
88 | int(0 or -1)
   | ^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
87 | # snapshot: unnecessary-cast-to-int
   - int(0 or -1)
88 + 0 or -1
89 |
   |


error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:92:4
   |
92 | if int(1 + 2) * 3:
   |    ^^^^^^^^^^
help: Remove unnecessary `int` call
   |
91 | # snapshot: unnecessary-cast-to-int
   - if int(1 + 2) * 3:
92 + if (1 + 2) * 3:
93 |     ...
   |
```

The `ceil`, `floor`, and `trunc` results are inferred less precisely, so Ruff marks removing these
casts unsafe.

```py

# snapshot: unnecessary-cast-to-int
int(math.ceil())
# snapshot: unnecessary-cast-to-int
int(math.floor())
# snapshot: unnecessary-cast-to-int
int(math.trunc())

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
  --> src/mdtest_snippet.py:98:1
   |
98 | int(math.ceil())
   | ^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
   |
97 | # snapshot: unnecessary-cast-to-int
   - int(math.ceil())
98 + math.ceil()
99 | # snapshot: unnecessary-cast-to-int
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:100:1
    |
100 | int(math.floor())
    | ^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
    |
99  | # snapshot: unnecessary-cast-to-int
    - int(math.floor())
100 + math.floor()
101 | # snapshot: unnecessary-cast-to-int
    |
note: This is an unsafe fix and may change runtime behavior


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:102:1
    |
102 | int(math.trunc())
    | ^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
    |
101 | # snapshot: unnecessary-cast-to-int
    - int(math.trunc())
102 + math.trunc()
103 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Casts around `round` calls using inferred or unknown values are also removed only by an unsafe
fix.

```py
# snapshot: unnecessary-cast-to-int
int(round(inferred_int, 0))
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(round(inferred_int, 10))

# snapshot: unnecessary-cast-to-int
int(round(inferred_int))
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(round(inferred_int, None))

# snapshot: unnecessary-cast-to-int
int(round(inferred_float))
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(round(inferred_float, None))

# snapshot: unnecessary-cast-to-int
int(round(unknown))
# error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
int(round(unknown, None))

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:105:1
    |
105 | int(round(inferred_int, 0))
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
    |
104 | # snapshot: unnecessary-cast-to-int
    - int(round(inferred_int, 0))
105 + round(inferred_int, 0)
106 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
    |
note: This is an unsafe fix and may change runtime behavior


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:110:1
    |
110 | int(round(inferred_int))
    | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
    |
109 | # snapshot: unnecessary-cast-to-int
    - int(round(inferred_int))
110 + round(inferred_int)
111 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
    |
note: This is an unsafe fix and may change runtime behavior


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:115:1
    |
115 | int(round(inferred_float))
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
    |
114 | # snapshot: unnecessary-cast-to-int
    - int(round(inferred_float))
115 + round(inferred_float)
116 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
    |
note: This is an unsafe fix and may change runtime behavior


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:120:1
    |
120 | int(round(unknown))
    | ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
    |
119 | # snapshot: unnecessary-cast-to-int
    - int(round(unknown))
120 + round(unknown)
121 | # error: 1 [unnecessary-cast-to-int] "Value being cast to `int` is already an integer"
    |
note: This is an unsafe fix and may change runtime behavior
```

Unknown digit counts, float results, unexpected argument types, and extra arguments are not
reported.

```py


int(round(1, unknown))
int(round(1., unknown))

int(round(1., 0))
int(round(inferred_float, 0))

int(round(inferred_int, unknown))
int(round(inferred_float, unknown))

int(round(unknown, 0))
int(round(unknown, unknown))

int(round(0, 3.14))
int(round(inferred_int, 3.14))

int(round(0, 0), base)
int(round(0, 0, extra=keyword))

```

Other unknown, floating-point, complex, or awaited values are accepted.

```py
int(foo if ... else 4)

int(3.14)
int(2.8j)

async def f():
    int(await f())

int(foo.bar)
int(bar([1][False]))

```

Comparison expressions produce booleans, so these casts are accepted.

```py
int(1 == 1)
int(1 != 1)
int(1 < 1)
int(1 <= 1)
int(1 > 1)
int(1 >= 1)
int(1 in 1)
int(1 not in 1)
int(1 is 1)
int(2 is not 3)
int(foo in 1)
int(foo not in 1)
int(foo is 1)
int(foo is not 1)

int(1 == 2 == 3)
int(foo == 1)
int(foo != 1)
int(foo < 1)
int(foo <= 1)
int(foo > 1)
int(foo >= 1)

```

Operations involving unknown values and expressions whose result is not inferred as an integer are
accepted.

```py
int(v := {}[{}['']])

int(foo + 1)
int(foo - 1)
int(foo * 1)
int(foo @ 1)
int(foo / 1)
int(foo % 1)
int(foo ** 1)
int(foo << 1)
int(foo >> 1)
int(foo | 1)
int(foo ^ 1)
int(foo & 1)
int(foo // 1)

int(v := 3.7)

int(not 109)

int(1 / 1)
int(1 @ 1)

```

Multiline arithmetic and `round` expressions retain the required grouping in their fixes.

```py
int(1. if ... else .2)

# snapshot: unnecessary-cast-to-int
int(1 +
    1)

# snapshot: unnecessary-cast-to-int
int(round(1,
          0))

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:204:1
    |
204 | / int(1 +
205 | |     1)
    | |______^
help: Remove unnecessary `int` call
    |
203 | # snapshot: unnecessary-cast-to-int
    - int(1 +
204 + (1 +
205 |     1)
    |


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:208:1
    |
208 | / int(round(1,
209 | |           0))
    | |_____________^
help: Remove unnecessary `int` call
    |
207 | # snapshot: unnecessary-cast-to-int
    - int(round(1,
    -           0))
208 + round(1,
209 +           0)
210 |
    |
```

A call whose opening parenthesis starts on the next line needs surrounding parentheses after
removal ([#15263](https://github.com/astral-sh/ruff/issues/15263)).

```py
# snapshot: unnecessary-cast-to-int
int(round
(1))

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:212:1
    |
212 | / int(round
213 | | (1))
    | |____^
help: Remove unnecessary `int` call
    |
211 | # snapshot: unnecessary-cast-to-int
    - int(round
212 + (round
213 | (1))
    |
```

A split attribute access also needs parentheses.

```py
# snapshot: unnecessary-cast-to-int
int(math
.floor(1.5))

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:216:1
    |
216 | / int(math
217 | | .floor(1.5))
    | |____________^
help: Remove unnecessary `int` call
    |
215 | # snapshot: unnecessary-cast-to-int
    - int(math
216 + (math
217 | .floor(1.5))
    |
note: This is an unsafe fix and may change runtime behavior
```

Comments between the callee and its argument remain inside the replacement.

```py
# snapshot: unnecessary-cast-to-int
int(round # a comment
# and another comment
(10)
)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:220:1
    |
220 | / int(round # a comment
221 | | # and another comment
222 | | (10)
223 | | )
    | |_^
help: Remove unnecessary `int` call
    |
219 | # snapshot: unnecessary-cast-to-int
    - int(round # a comment
220 + (round # a comment
221 | # and another comment
    - (10)
    - )
222 + (10))
223 |
    |
```

Ordinary spacing around a call does not require extra parentheses.

```py
# snapshot: unnecessary-cast-to-int
int(round (17)) # this is safe without parens

# snapshot: unnecessary-cast-to-int
int( round (
                17
            )) # this is also safe without parens

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:226:1
    |
226 | int(round (17)) # this is safe without parens
    | ^^^^^^^^^^^^^^^
help: Remove unnecessary `int` call
    |
225 | # snapshot: unnecessary-cast-to-int
    - int(round (17)) # this is safe without parens
226 + round (17) # this is safe without parens
227 |
    |


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:229:1
    |
229 | / int( round (
230 | |                 17
231 | |             )) # this is also safe without parens
    | |______________^
help: Remove unnecessary `int` call
    |
228 | # snapshot: unnecessary-cast-to-int
    - int( round (
229 + round (
230 |                 17
    -             )) # this is also safe without parens
231 +             ) # this is also safe without parens
232 |
    |
```

Parenthesized callees keep any intervening comments.

```py
# snapshot: unnecessary-cast-to-int
int((round)  # Comment
(42)
)

# snapshot: unnecessary-cast-to-int
int((round  # Comment
)(42)
)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:234:1
    |
234 | / int((round)  # Comment
235 | | (42)
236 | | )
    | |_^
help: Remove unnecessary `int` call
    |
233 | # snapshot: unnecessary-cast-to-int
    - int((round)  # Comment
    - (42)
    - )
234 + ((round)  # Comment
235 + (42))
236 |
    |


error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:239:1
    |
239 | / int((round  # Comment
240 | | )(42)
241 | | )
    | |_^
help: Remove unnecessary `int` call
    |
238 | # snapshot: unnecessary-cast-to-int
    - int((round  # Comment
239 + (round  # Comment
240 | )(42)
    - )
241 |
    |
```

Deleting a comment attached to the outer cast makes the fix unsafe.

```py
# snapshot: unnecessary-cast-to-int
int(  # Unsafe fix because of this comment
(  # Comment
    (round
)  # Comment
)(42)
)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:244:1
    |
244 | / int(  # Unsafe fix because of this comment
245 | | (  # Comment
246 | |     (round
247 | | )  # Comment
248 | | )(42)
249 | | )
    | |_^
help: Remove unnecessary `int` call
    |
243 | # snapshot: unnecessary-cast-to-int
    - int(  # Unsafe fix because of this comment
244 | (  # Comment
245 |     (round
246 | )  # Comment
247 | )(42)
    - )
248 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A comment following the inner call also makes removal unsafe if it would be deleted.

```py
# snapshot: unnecessary-cast-to-int
int(
    round(
        42
    ) # unsafe fix because of this comment
)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:252:1
    |
252 | / int(
253 | |     round(
254 | |         42
255 | |     ) # unsafe fix because of this comment
256 | | )
    | |_^
help: Remove unnecessary `int` call
    |
251 | # snapshot: unnecessary-cast-to-int
    - int(
    -     round(
252 + round(
253 |         42
    -     ) # unsafe fix because of this comment
    - )
254 +     )
255 |
    |
note: This is an unsafe fix and may change runtime behavior
```

The same applies to a comment before the outer closing parenthesis.

```py
# snapshot: unnecessary-cast-to-int
int(
    round(
        42
    )
# unsafe fix because of this comment
)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:259:1
    |
259 | / int(
260 | |     round(
261 | |         42
262 | |     )
263 | | # unsafe fix because of this comment
264 | | )
    | |_^
help: Remove unnecessary `int` call
    |
258 | # snapshot: unnecessary-cast-to-int
    - int(
    -     round(
259 + round(
260 |         42
261 |     )
    - # unsafe fix because of this comment
    - )
262 |
    |
note: This is an unsafe fix and may change runtime behavior
```

An integer literal used as an attribute receiver still needs parentheses.

```py
# snapshot: unnecessary-cast-to-int
int(1).real

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:267:1
    |
267 | int(1).real
    | ^^^^^^
help: Remove unnecessary `int` call
    |
266 | # snapshot: unnecessary-cast-to-int
    - int(1).real
267 + (1).real
268 |
    |
```

Parentheses keep an integer literal separated from an adjacent keyword.

```py
# snapshot: unnecessary-cast-to-int
int(1)and True

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:270:1
    |
270 | int(1)and True
    | ^^^^^^
help: Remove unnecessary `int` call
    |
269 | # snapshot: unnecessary-cast-to-int
    - int(1)and True
270 + (1)and True
271 |
    |
```

A parenthesized `int` callee is recognized too.

```py
def parenthesized_callee():
    # snapshot: unnecessary-cast-to-int
    return(int)(1)

```

```snapshot
error[RUF046]: Value being cast to `int` is already an integer
   --> src/mdtest_snippet.py:274:11
    |
274 |     return(int)(1)
    |           ^^^^^^^^
help: Remove unnecessary `int` call
    |
273 |     # snapshot: unnecessary-cast-to-int
    -     return(int)(1)
274 +     return(1)
    |
```

<!-- fmt:on -->
