# `if-stmt-min-max` (`PLR1730`)

```toml
target-version = "py315"
lint.select = ["PLR1730"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Replacing bounded assignments

<!-- fmt:off -->

Ruff replaces a comparison followed by assignment of the compared value with the corresponding `min`
or `max` call.

```py



a, b = [], []

```

For non-strict comparisons assigning the left operand, the compared value comes first in the
replacement.

```py
# snapshot: if-stmt-min-max
if a >= b:
    a = b

# snapshot: if-stmt-min-max
if a <= b:
    a = b

```

```snapshot
error[PLR1730]: Replace `if` statement with `a = min(b, a)`
 --> src/mdtest_snippet.py:7:1
  |
7 | / if a >= b:
8 | |     a = b
  | |_________^
help: Replace with `a = min(b, a)`
  |
6 | # snapshot: if-stmt-min-max
  - if a >= b:
  -     a = b
7 + a = min(b, a)
8 |
  |


error[PLR1730]: Replace `if` statement with `a = max(b, a)`
  --> src/mdtest_snippet.py:11:1
   |
11 | / if a <= b:
12 | |     a = b
   | |_________^
help: Replace with `a = max(b, a)`
   |
10 | # snapshot: if-stmt-min-max
   - if a <= b:
   -     a = b
11 + a = max(b, a)
12 |
   |
```

Assigning the right operand reverses which value is updated and which extremum is needed.

```py
# snapshot: if-stmt-min-max
if a <= b:
    b = a

# snapshot: if-stmt-min-max
if a >= b:
    b = a

```

```snapshot
error[PLR1730]: Replace `if` statement with `b = min(a, b)`
  --> src/mdtest_snippet.py:15:1
   |
15 | / if a <= b:
16 | |     b = a
   | |_________^
help: Replace with `b = min(a, b)`
   |
14 | # snapshot: if-stmt-min-max
   - if a <= b:
   -     b = a
15 + b = min(a, b)
16 |
   |


error[PLR1730]: Replace `if` statement with `b = max(a, b)`
  --> src/mdtest_snippet.py:19:1
   |
19 | / if a >= b:
20 | |     b = a
   | |_________^
help: Replace with `b = max(a, b)`
   |
18 | # snapshot: if-stmt-min-max
   - if a >= b:
   -     b = a
19 + b = max(a, b)
20 |
   |
```

Strict comparisons preserve the original assignment target as the first argument.

```py
# snapshot: if-stmt-min-max
if a > b:
    a = b

# snapshot: if-stmt-min-max
if a < b:
    a = b

```

```snapshot
error[PLR1730]: Replace `if` statement with `a = min(a, b)`
  --> src/mdtest_snippet.py:23:1
   |
23 | / if a > b:
24 | |     a = b
   | |_________^
help: Replace with `a = min(a, b)`
   |
22 | # snapshot: if-stmt-min-max
   - if a > b:
   -     a = b
23 + a = min(a, b)
24 |
   |


error[PLR1730]: Replace `if` statement with `a = max(a, b)`
  --> src/mdtest_snippet.py:27:1
   |
27 | / if a < b:
28 | |     a = b
   | |_________^
help: Replace with `a = max(a, b)`
   |
26 | # snapshot: if-stmt-min-max
   - if a < b:
   -     a = b
27 + a = max(a, b)
28 |
   |
```

The same strict-comparison patterns can update the right operand.

```py
# snapshot: if-stmt-min-max
if a < b:
    b = a

# snapshot: if-stmt-min-max
if a > b:
    b = a


```

```snapshot
error[PLR1730]: Replace `if` statement with `b = min(b, a)`
  --> src/mdtest_snippet.py:31:1
   |
31 | / if a < b:
32 | |     b = a
   | |_________^
help: Replace with `b = min(b, a)`
   |
30 | # snapshot: if-stmt-min-max
   - if a < b:
   -     b = a
31 + b = min(b, a)
32 |
   |


error[PLR1730]: Replace `if` statement with `b = max(b, a)`
  --> src/mdtest_snippet.py:35:1
   |
35 | / if a > b:
36 | |     b = a
   | |_________^
help: Replace with `b = max(b, a)`
   |
34 | # snapshot: if-stmt-min-max
   - if a > b:
   -     b = a
35 + b = max(b, a)
36 |
   |
```

Literal bounds are supported for both strict and non-strict comparisons.

```py
value = 10
value2 = 0
value3 = 3

# snapshot: if-stmt-min-max
if value < 10:
    value = 10

# snapshot: if-stmt-min-max
if value <= 10:
    value = 10

```

```snapshot
error[PLR1730]: Replace `if` statement with `value = max(value, 10)`
  --> src/mdtest_snippet.py:44:1
   |
44 | / if value < 10:
45 | |     value = 10
   | |______________^
help: Replace with `value = max(value, 10)`
   |
43 | # snapshot: if-stmt-min-max
   - if value < 10:
   -     value = 10
44 + value = max(value, 10)
45 |
   |


error[PLR1730]: Replace `if` statement with `value = max(10, value)`
  --> src/mdtest_snippet.py:48:1
   |
48 | / if value <= 10:
49 | |     value = 10
   | |______________^
help: Replace with `value = max(10, value)`
   |
47 | # snapshot: if-stmt-min-max
   - if value <= 10:
   -     value = 10
48 + value = max(10, value)
49 |
   |
```

The replacement can use another variable or a literal for either a lower or upper bound.

```py
# error: 1 [if-stmt-min-max] "Replace `if` statement with `value = max(value, value2)`"
if value < value2:
    value = value2

# snapshot: if-stmt-min-max
if value > 10:
    value = 10

# snapshot: if-stmt-min-max
if value >= 10:
    value = 10

# error: 1 [if-stmt-min-max] "Replace `if` statement with `value = min(value, value2)`"
if value > value2:
    value = value2

```

```snapshot
error[PLR1730]: Replace `if` statement with `value = min(value, 10)`
  --> src/mdtest_snippet.py:56:1
   |
56 | / if value > 10:
57 | |     value = 10
   | |______________^
help: Replace with `value = min(value, 10)`
   |
55 | # snapshot: if-stmt-min-max
   - if value > 10:
   -     value = 10
56 + value = min(value, 10)
57 |
   |


error[PLR1730]: Replace `if` statement with `value = min(10, value)`
  --> src/mdtest_snippet.py:60:1
   |
60 | / if value >= 10:
61 | |     value = 10
   | |______________^
help: Replace with `value = min(10, value)`
   |
59 | # snapshot: if-stmt-min-max
   - if value >= 10:
   -     value = 10
60 + value = min(10, value)
61 |
   |
```

An attribute assignment can be replaced in the same way.

```py

class A:
    def __init__(self):
        self.value = 13


A1 = A()


# snapshot: if-stmt-min-max
if A1.value < 10:
    A1.value = 10

# snapshot: if-stmt-min-max
if A1.value > 10:
    A1.value = 10


```

```snapshot
error[PLR1730]: Replace `if` statement with `A1.value = max(A1.value, 10)`
  --> src/mdtest_snippet.py:77:1
   |
77 | / if A1.value < 10:
78 | |     A1.value = 10
   | |_________________^
help: Replace with `A1.value = max(A1.value, 10)`
   |
76 | # snapshot: if-stmt-min-max
   - if A1.value < 10:
   -     A1.value = 10
77 + A1.value = max(A1.value, 10)
78 |
   |


error[PLR1730]: Replace `if` statement with `A1.value = min(A1.value, 10)`
  --> src/mdtest_snippet.py:81:1
   |
81 | / if A1.value > 10:
82 | |     A1.value = 10
   | |_________________^
help: Replace with `A1.value = min(A1.value, 10)`
   |
80 | # snapshot: if-stmt-min-max
   - if A1.value > 10:
   -     A1.value = 10
81 + A1.value = min(A1.value, 10)
82 |
   |
```

Comparisons between objects with custom comparison methods are checked too. A comment on the
`if` header makes the fix unsafe because the replacement removes it.

```py
class AA:
    def __init__(self, value):
        self.value = value

    def __gt__(self, b):
        return self.value > b

    def __ge__(self, b):
        return self.value >= b

    def __lt__(self, b):
        return self.value < b

    def __le__(self, b):
        return self.value <= b


A1 = AA(0)
A2 = AA(3)

# snapshot: if-stmt-min-max
if A2 < A1:  # [max-instead-of-if]
    A2 = A1

# error: 1 [if-stmt-min-max] "Replace `if` statement with `A2 = max(A1, A2)`"
if A2 <= A1:  # [max-instead-of-if]
    A2 = A1

# snapshot: if-stmt-min-max
if A2 > A1:  # [min-instead-of-if]
    A2 = A1

# error: 1 [if-stmt-min-max] "Replace `if` statement with `A2 = min(A1, A2)`"
if A2 >= A1:  # [min-instead-of-if]
    A2 = A1

```

```snapshot
error[PLR1730]: Replace `if` statement with `A2 = max(A2, A1)`
   --> src/mdtest_snippet.py:106:1
    |
106 | / if A2 < A1:  # [max-instead-of-if]
107 | |     A2 = A1
    | |___________^
help: Replace with `A2 = max(A2, A1)`
    |
105 | # snapshot: if-stmt-min-max
    - if A2 < A1:  # [max-instead-of-if]
    -     A2 = A1
106 + A2 = max(A2, A1)
107 |
    |
note: This is an unsafe fix and may change runtime behavior


error[PLR1730]: Replace `if` statement with `A2 = min(A2, A1)`
   --> src/mdtest_snippet.py:114:1
    |
114 | / if A2 > A1:  # [min-instead-of-if]
115 | |     A2 = A1
    | |___________^
help: Replace with `A2 = min(A2, A1)`
    |
113 | # snapshot: if-stmt-min-max
    - if A2 > A1:  # [min-instead-of-if]
    -     A2 = A1
114 + A2 = min(A2, A1)
115 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Different assigned values, multiple statements, chained comparisons, and `else` or `elif` branches
are not replaced.

```py
if value < 10:
    value = 2

if value <= 3:
    value = 5

if value < 10:
    value = 2
    value2 = 3

if value < value2:
    value = value3

if value < 5:
    value = value3

if 2 < value <= 3:
    value = 1

if value < 10:
    value = 10
else:
    value = 3

if value <= 3:
    value = 5
elif value == 3:
    value = 2

```

The same exclusions apply to the reversed comparisons.

```py
if value > 10:
    value = 2

if value >= 3:
    value = 5

if value > 10:
    value = 2
    value2 = 3

if value > value2:
    value = value3

if value > 5:
    value = value3

if 2 > value >= 3:
    value = 1

if value > 10:
    value = 10
else:
    value = 3

if value >= 3:
    value = 5
elif value == 3:
    value = 2

```

A parenthesized attribute target is matched to the equivalent unparenthesized expression.

```py
# snapshot: if-stmt-min-max
if value.attr > 3:
    (
        value.
        attr
    ) = 3
```

```snapshot
error[PLR1730]: Replace `if` statement with `min` call
   --> src/mdtest_snippet.py:180:1
    |
180 | / if value.attr > 3:
181 | |     (
182 | |         value.
183 | |         attr
184 | |     ) = 3
    | |_________^
help: Replace with `min` call
    |
179 | # snapshot: if-stmt-min-max
    - if value.attr > 3:
    -     (
180 + (
181 |         value.
182 |         attr
    -     ) = 3
183 +     ) = min(value.attr, 3)
184 |
    |
```

Instance attributes can be bounded in either comparison orientation.

```py

class Foo:
    _min = 0
    _max = 0

    def foo(self, value) -> None:
        # snapshot: if-stmt-min-max
        if value < self._min:
            self._min = value
        # snapshot: if-stmt-min-max
        if value > self._max:
            self._max = value

        # snapshot: if-stmt-min-max
        if self._min < value:
            self._min = value
        # snapshot: if-stmt-min-max
        if self._max > value:
            self._max = value
```

```snapshot
error[PLR1730]: Replace `if` statement with `self._min = min(self._min, value)`
   --> src/mdtest_snippet.py:192:9
    |
192 | /         if value < self._min:
193 | |             self._min = value
    | |_____________________________^
help: Replace with `self._min = min(self._min, value)`
    |
191 |         # snapshot: if-stmt-min-max
    -         if value < self._min:
    -             self._min = value
192 +         self._min = min(self._min, value)
193 |         # snapshot: if-stmt-min-max
    |


error[PLR1730]: Replace `if` statement with `self._max = max(self._max, value)`
   --> src/mdtest_snippet.py:195:9
    |
195 | /         if value > self._max:
196 | |             self._max = value
    | |_____________________________^
help: Replace with `self._max = max(self._max, value)`
    |
194 |         # snapshot: if-stmt-min-max
    -         if value > self._max:
    -             self._max = value
195 +         self._max = max(self._max, value)
196 |
    |


error[PLR1730]: Replace `if` statement with `self._min = max(self._min, value)`
   --> src/mdtest_snippet.py:199:9
    |
199 | /         if self._min < value:
200 | |             self._min = value
    | |_____________________________^
help: Replace with `self._min = max(self._min, value)`
    |
198 |         # snapshot: if-stmt-min-max
    -         if self._min < value:
    -             self._min = value
199 +         self._min = max(self._min, value)
200 |         # snapshot: if-stmt-min-max
    |


error[PLR1730]: Replace `if` statement with `self._max = min(self._max, value)`
   --> src/mdtest_snippet.py:202:9
    |
202 | /         if self._max > value:
203 | |             self._max = value
    | |_____________________________^
help: Replace with `self._max = min(self._max, value)`
    |
201 |         # snapshot: if-stmt-min-max
    -         if self._max > value:
    -             self._max = value
202 +         self._max = min(self._max, value)
203 |
    |
```

Non-strict comparisons preserve their corresponding argument order.

```py

        # error: 9 [if-stmt-min-max] "Replace `if` statement with `self._min = min(value, self._min)`"
        if value <= self._min:
            self._min = value
        # error: 9 [if-stmt-min-max] "Replace `if` statement with `self._max = max(value, self._max)`"
        if value >= self._max:
            self._max = value

        # error: 9 [if-stmt-min-max] "Replace `if` statement with `self._min = max(value, self._min)`"
        if self._min <= value:
            self._min = value
        # error: 9 [if-stmt-min-max] "Replace `if` statement with `self._max = min(value, self._max)`"
        if self._max >= value:
            self._max = value

```

Dictionary subscript targets are matched structurally; the replacement selects the corresponding
extremum.

```py

counter = {"a": 0, "b": 0}

# snapshot: if-stmt-min-max
if counter["a"] <= counter["b"]:
    counter["a"] = counter["b"]

# snapshot: if-stmt-min-max
if counter["a"] <= counter["b"]:
    counter["b"] = counter["a"]

# snapshot: if-stmt-min-max
if counter["a"] > counter["b"]:
    counter["b"] = counter["a"]


```

```snapshot
error[PLR1730]: Replace `if` statement with `counter["a"] = max(counter["b"], counter["a"])`
   --> src/mdtest_snippet.py:223:1
    |
223 | / if counter["a"] <= counter["b"]:
224 | |     counter["a"] = counter["b"]
    | |_______________________________^
help: Replace with `counter["a"] = max(counter["b"], counter["a"])`
    |
222 | # snapshot: if-stmt-min-max
    - if counter["a"] <= counter["b"]:
    -     counter["a"] = counter["b"]
223 + counter["a"] = max(counter["b"], counter["a"])
224 |
    |


error[PLR1730]: Replace `if` statement with `counter["b"] = min(counter["a"], counter["b"])`
   --> src/mdtest_snippet.py:227:1
    |
227 | / if counter["a"] <= counter["b"]:
228 | |     counter["b"] = counter["a"]
    | |_______________________________^
help: Replace with `counter["b"] = min(counter["a"], counter["b"])`
    |
226 | # snapshot: if-stmt-min-max
    - if counter["a"] <= counter["b"]:
    -     counter["b"] = counter["a"]
227 + counter["b"] = min(counter["a"], counter["b"])
228 |
    |


error[PLR1730]: Replace `if` statement with `counter["b"] = max(counter["b"], counter["a"])`
   --> src/mdtest_snippet.py:231:1
    |
231 | / if counter["a"] > counter["b"]:
232 | |     counter["b"] = counter["a"]
    | |_______________________________^
help: Replace with `counter["b"] = max(counter["b"], counter["a"])`
    |
230 | # snapshot: if-stmt-min-max
    - if counter["a"] > counter["b"]:
    -     counter["b"] = counter["a"]
231 + counter["b"] = max(counter["b"], counter["a"])
232 |
    |
```

A comment inside the removed `if` body makes the fix unsafe
([#17311](https://github.com/astral-sh/ruff/issues/17311)).

```py

a, b = [], []
# snapshot: if-stmt-min-max
if a >= b:
    # very important comment
    a = b
```

```snapshot
error[PLR1730]: Replace `if` statement with `a = min(b, a)`
   --> src/mdtest_snippet.py:238:1
    |
238 | / if a >= b:
239 | |     # very important comment
240 | |     a = b
    | |_________^
help: Replace with `a = min(b, a)`
    |
237 | # snapshot: if-stmt-min-max
    - if a >= b:
    -     # very important comment
    -     a = b
238 + a = min(b, a)
239 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A trailing comment on the assignment is retained by the safe fix.

```py

# snapshot: if-stmt-min-max
if a >= b:
    a = b  # very important comment

```

```snapshot
error[PLR1730]: Replace `if` statement with `a = min(b, a)`
   --> src/mdtest_snippet.py:243:1
    |
243 | / if a >= b:
244 | |     a = b  # very important comment
    | |_________^
help: Replace with `a = min(b, a)`
    |
242 | # snapshot: if-stmt-min-max
    - if a >= b:
    -     a = b  # very important comment
243 + a = min(b, a)  # very important comment
    |
```

<!-- fmt:on -->
