# `len-test` (`PLC1802`)

```toml
target-version = "py315"
lint.select = ["PLC1802"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Length calls in truth tests

<!-- fmt:off -->

Ruff replaces `len(value)` used directly as a condition with the value itself when it can infer an
appropriate collection type. The ordinary fixes are safe.

```py
# snapshot: len-test
if len('TEST'):  # [PLC1802]
    pass

# snapshot: len-test
if not len('TEST'):  # [PLC1802]
    pass

z = []
# snapshot: len-test
if z and len(['T', 'E', 'S', 'T']):  # [PLC1802]
    pass

# snapshot: len-test
if True or len('TEST'):  # [PLC1802]
    pass

```

```snapshot
error[PLC1802]: `len('TEST')` used as condition without comparison
 --> src/mdtest_snippet.py:2:4
  |
2 | if len('TEST'):  # [PLC1802]
  |    ^^^^^^^^^^^
help: Remove `len`
  |
1 | # snapshot: len-test
  - if len('TEST'):  # [PLC1802]
2 + if 'TEST':  # [PLC1802]
3 |     pass
  |


error[PLC1802]: `len('TEST')` used as condition without comparison
 --> src/mdtest_snippet.py:6:8
  |
6 | if not len('TEST'):  # [PLC1802]
  |        ^^^^^^^^^^^
help: Remove `len`
  |
5 | # snapshot: len-test
  - if not len('TEST'):  # [PLC1802]
6 + if not 'TEST':  # [PLC1802]
7 |     pass
  |


error[PLC1802]: `len(['T', 'E', 'S', 'T'])` used as condition without comparison
  --> src/mdtest_snippet.py:11:10
   |
11 | if z and len(['T', 'E', 'S', 'T']):  # [PLC1802]
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `len`
   |
10 | # snapshot: len-test
   - if z and len(['T', 'E', 'S', 'T']):  # [PLC1802]
11 + if z and ['T', 'E', 'S', 'T']:  # [PLC1802]
12 |     pass
   |


error[PLC1802]: `len('TEST')` used as condition without comparison
  --> src/mdtest_snippet.py:15:12
   |
15 | if True or len('TEST'):  # [PLC1802]
   |            ^^^^^^^^^^^
help: Remove `len`
   |
14 | # snapshot: len-test
   - if True or len('TEST'):  # [PLC1802]
15 + if True or 'TEST':  # [PLC1802]
16 |     pass
   |
```

Explicit length comparisons, including chained comparisons, are accepted.

```py
if len('TEST') == 0:  # Should be fine
    pass

if len('TEST') < 1:  # Should be fine
    pass

if len('TEST') <= 0:  # Should be fine
    pass

if 1 > len('TEST'):  # Should be fine
    pass

if 0 >= len('TEST'):  # Should be fine
    pass

if z and len('TEST') == 0:  # Should be fine
    pass

if 0 == len('TEST') < 10:  # Should be fine
    pass

# Should be fine
if 0 < 1 <= len('TEST') < 10:  # [comparison-of-constants]
    pass

if 10 > len('TEST') != 0:  # Should be fine
    pass

if 10 > len('TEST') > 1 > 0:  # Should be fine
    pass

if 0 <= len('TEST') < 100:  # Should be fine
    pass

if z or 10 > len('TEST') != 0:  # Should be fine
    pass
```

Conditions in `elif` branches are checked too.

```py

if z:
    pass
# snapshot: len-test
elif len('TEST'):  # [PLC1802]
    pass

if z:
    pass
# snapshot: len-test
elif not len('TEST'):  # [PLC1802]
    pass

```

```snapshot
error[PLC1802]: `len('TEST')` used as condition without comparison
  --> src/mdtest_snippet.py:58:6
   |
58 | elif len('TEST'):  # [PLC1802]
   |      ^^^^^^^^^^^
help: Remove `len`
   |
57 | # snapshot: len-test
   - elif len('TEST'):  # [PLC1802]
58 + elif 'TEST':  # [PLC1802]
59 |     pass
   |


error[PLC1802]: `len('TEST')` used as condition without comparison
  --> src/mdtest_snippet.py:64:10
   |
64 | elif not len('TEST'):  # [PLC1802]
   |          ^^^^^^^^^^^
help: Remove `len`
   |
63 | # snapshot: len-test
   - elif not len('TEST'):  # [PLC1802]
64 + elif not 'TEST':  # [PLC1802]
65 |     pass
   |
```

The rule also checks `while` conditions, including boolean combinations.

```py
# snapshot: len-test
while len('TEST'):  # [PLC1802]
    pass

# snapshot: len-test
while not len('TEST'):  # [PLC1802]
    pass

# snapshot: len-test
while z and len('TEST'):  # [PLC1802]
    pass

# snapshot: len-test
while not len('TEST') and z:  # [PLC1802]
    pass

```

```snapshot
error[PLC1802]: `len('TEST')` used as condition without comparison
  --> src/mdtest_snippet.py:68:7
   |
68 | while len('TEST'):  # [PLC1802]
   |       ^^^^^^^^^^^
help: Remove `len`
   |
67 | # snapshot: len-test
   - while len('TEST'):  # [PLC1802]
68 + while 'TEST':  # [PLC1802]
69 |     pass
   |


error[PLC1802]: `len('TEST')` used as condition without comparison
  --> src/mdtest_snippet.py:72:11
   |
72 | while not len('TEST'):  # [PLC1802]
   |           ^^^^^^^^^^^
help: Remove `len`
   |
71 | # snapshot: len-test
   - while not len('TEST'):  # [PLC1802]
72 + while not 'TEST':  # [PLC1802]
73 |     pass
   |


error[PLC1802]: `len('TEST')` used as condition without comparison
  --> src/mdtest_snippet.py:76:13
   |
76 | while z and len('TEST'):  # [PLC1802]
   |             ^^^^^^^^^^^
help: Remove `len`
   |
75 | # snapshot: len-test
   - while z and len('TEST'):  # [PLC1802]
76 + while z and 'TEST':  # [PLC1802]
77 |     pass
   |


error[PLC1802]: `len('TEST')` used as condition without comparison
  --> src/mdtest_snippet.py:80:11
   |
80 | while not len('TEST') and z:  # [PLC1802]
   |           ^^^^^^^^^^^
help: Remove `len`
   |
79 | # snapshot: len-test
   - while not len('TEST') and z:  # [PLC1802]
80 + while not 'TEST' and z:  # [PLC1802]
81 |     pass
   |
```

Comparisons, noncondition boolean values, return values, conditional-expression values, and
assertion messages are not treated as direct truth tests.

```py
assert len('TEST') > 0  # Should be fine

x = 1 if len('TEST') != 0 else 2  # Should be fine

f_o_o = len('TEST') or 42  # Should be fine

a = x and len(x)  # Should be fine

def some_func():
    return len('TEST') > 0  # Should be fine

def github_issue_1325():
    l = [1, 2, 3]
    length = len(l) if l else 0  # Should be fine
    return length

def github_issue_1331(*args):
    assert False, len(args)  # Should be fine

```

Assertions are truth-test contexts, including nested `and` and `or` expressions.

```py
def github_issue_1331_v2(*args):
    # snapshot: len-test
    assert len(args), args  # [PLC1802]

def github_issue_1331_v3(*args):
    # snapshot: len-test
    assert len(args) or z, args  # [PLC1802]

def github_issue_1331_v4(*args):
    # snapshot: len-test
    assert z and len(args), args  # [PLC1802]

def github_issue_1331_v5(**args):
    # snapshot: len-test
    assert z and len(args), args  # [PLC1802]

```

```snapshot
error[PLC1802]: `len(args)` used as condition without comparison
   --> src/mdtest_snippet.py:104:12
    |
104 |     assert len(args), args  # [PLC1802]
    |            ^^^^^^^^^
help: Remove `len`
    |
103 |     # snapshot: len-test
    -     assert len(args), args  # [PLC1802]
104 +     assert args, args  # [PLC1802]
105 |
    |


error[PLC1802]: `len(args)` used as condition without comparison
   --> src/mdtest_snippet.py:108:12
    |
108 |     assert len(args) or z, args  # [PLC1802]
    |            ^^^^^^^^^
help: Remove `len`
    |
107 |     # snapshot: len-test
    -     assert len(args) or z, args  # [PLC1802]
108 +     assert args or z, args  # [PLC1802]
109 |
    |


error[PLC1802]: `len(args)` used as condition without comparison
   --> src/mdtest_snippet.py:112:18
    |
112 |     assert z and len(args), args  # [PLC1802]
    |                  ^^^^^^^^^
help: Remove `len`
    |
111 |     # snapshot: len-test
    -     assert z and len(args), args  # [PLC1802]
112 +     assert z and args, args  # [PLC1802]
113 |
    |


error[PLC1802]: `len(args)` used as condition without comparison
   --> src/mdtest_snippet.py:116:18
    |
116 |     assert z and len(args), args  # [PLC1802]
    |                  ^^^^^^^^^
help: Remove `len`
    |
115 |     # snapshot: len-test
    -     assert z and len(args), args  # [PLC1802]
116 +     assert z and args, args  # [PLC1802]
117 |
    |
```

The argument of `bool` is also a truth-test context.

```py
# snapshot: len-test
b = bool(len(z)) # [PLC1802]
# snapshot: len-test
c = bool(len('TEST') or 42) # [PLC1802]

```

```snapshot
error[PLC1802]: `len(z)` used as condition without comparison
   --> src/mdtest_snippet.py:119:10
    |
119 | b = bool(len(z)) # [PLC1802]
    |          ^^^^^^
help: Remove `len`
    |
118 | # snapshot: len-test
    - b = bool(len(z)) # [PLC1802]
119 + b = bool(z) # [PLC1802]
120 | # snapshot: len-test
    |


error[PLC1802]: `len('TEST')` used as condition without comparison
   --> src/mdtest_snippet.py:121:10
    |
121 | c = bool(len('TEST') or 42) # [PLC1802]
    |          ^^^^^^^^^^^
help: Remove `len`
    |
120 | # snapshot: len-test
    - c = bool(len('TEST') or 42) # [PLC1802]
121 + c = bool('TEST' or 42) # [PLC1802]
122 |
    |
```

Collection literals and recognized builtin constructors are checked, while user-defined classes
whose truthiness may differ are left unchanged.

```py
def github_issue_1879():

    class ClassWithBool(list):
        def __bool__(self):
            return True

    class ClassWithoutBool(list):
        pass

    class ChildClassWithBool(ClassWithBool):
        pass

    class ChildClassWithoutBool(ClassWithoutBool):
        pass

    assert len(ClassWithBool())
    assert len(ChildClassWithBool())
    assert len(ClassWithoutBool())
    assert len(ChildClassWithoutBool())
    # snapshot: len-test
    assert len(range(0))  # [PLC1802]
    # snapshot: len-test
    assert len([t + 1 for t in []])  # [PLC1802]
    # assert len(u + 1 for u in []) generator has no len
    # snapshot: len-test
    assert len({"1":(v + 1) for v in {}})  # [PLC1802]
    # snapshot: len-test
    assert len(set((w + 1) for w in set()))  # [PLC1802]
```

```snapshot
error[PLC1802]: `len(range(0))` used as condition without comparison
   --> src/mdtest_snippet.py:143:12
    |
143 |     assert len(range(0))  # [PLC1802]
    |            ^^^^^^^^^^^^^
help: Remove `len`
    |
142 |     # snapshot: len-test
    -     assert len(range(0))  # [PLC1802]
143 +     assert range(0)  # [PLC1802]
144 |     # snapshot: len-test
    |


error[PLC1802]: `len([t + 1 for t in []])` used as condition without comparison
   --> src/mdtest_snippet.py:145:12
    |
145 |     assert len([t + 1 for t in []])  # [PLC1802]
    |            ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `len`
    |
144 |     # snapshot: len-test
    -     assert len([t + 1 for t in []])  # [PLC1802]
145 +     assert [t + 1 for t in []]  # [PLC1802]
146 |     # assert len(u + 1 for u in []) generator has no len
    |


error[PLC1802]: `len({"1":(v + 1) for v in {}})` used as condition without comparison
   --> src/mdtest_snippet.py:148:12
    |
148 |     assert len({"1":(v + 1) for v in {}})  # [PLC1802]
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `len`
    |
147 |     # snapshot: len-test
    -     assert len({"1":(v + 1) for v in {}})  # [PLC1802]
148 +     assert {"1":(v + 1) for v in {}}  # [PLC1802]
149 |     # snapshot: len-test
    |


error[PLC1802]: `len(set((w + 1) for w in set()))` used as condition without comparison
   --> src/mdtest_snippet.py:150:12
    |
150 |     assert len(set((w + 1) for w in set()))  # [PLC1802]
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `len`
    |
149 |     # snapshot: len-test
    -     assert len(set((w + 1) for w in set()))  # [PLC1802]
150 +     assert set((w + 1) for w in set())  # [PLC1802]
151 |
    |
```

Unknown third-party values such as arrays and dataframes are not rewritten.

```py


    import numpy
    numpy_array = numpy.array([0])
    if len(numpy_array) > 0:
        print('numpy_array')
    if len(numpy_array):
        print('numpy_array')
    if numpy_array:
        print('b')

    import pandas as pd
    pandas_df = pd.DataFrame()
    if len(pandas_df):
        print("this works, but pylint tells me not to use len() without comparison")
    if len(pandas_df) > 0:
        print("this works and pylint likes it, but it's not the solution intended by PEP-8")
    if pandas_df:
        print("this does not work (truth value of dataframe is ambiguous)")

```

Ruff does not infer collection truthiness through these function-call results.

```py
    def function_returning_list(r):
        if r==1:
            return [1]
        return [2]

    def function_returning_int(r):
        if r==1:
            return 1
        return 2

    def function_returning_generator(r):
        for i in [r, 1, 2, 3]:
            yield i

    def function_returning_comprehension(r):
        return [x+1 for x in [r, 1, 2, 3]]

    def function_returning_function(r):
        return function_returning_generator(r)

    assert len(function_returning_list(z))
    assert len(function_returning_int(z))
    assert len(function_returning_generator(z))
    assert len(function_returning_comprehension(z))
    assert len(function_returning_function(z))

```

Undefined variables and subscripts with unknown types are left unchanged.

```py

def github_issue_4215():
    if len(undefined_var):  # [undefined-variable]
        pass
    if len(undefined_var2[0]):  # [undefined-variable]
        pass


```

A name inferred as a collection is checked across conditional rebinding and later deletion; a name
reassigned to an integer is not.

```py
def f(cond:bool):
    x = [1,2,3]
    if cond:
        x = [4,5,6]
    # snapshot: len-test
    if len(x): # this should be addressed
        print(x)

def g(cond:bool):
    x = [1,2,3]
    if cond:
        x = [4,5,6]
    # error: 8 [len-test] "`len(x)` used as condition without comparison"
    if len(x): # this should be addressed
        print(x)
    del x

def h(cond:bool):
    x = [1,2,3]
    x = 123
    if len(x): # ok
        print(x)

```

```snapshot
error[PLC1802]: `len(x)` used as condition without comparison
   --> src/mdtest_snippet.py:210:8
    |
210 |     if len(x): # this should be addressed
    |        ^^^^^^
help: Remove `len`
    |
209 |     # snapshot: len-test
    -     if len(x): # this should be addressed
210 +     if x: # this should be addressed
211 |         print(x)
    |
```

An unrelated parameter in a nested function does not shadow the outer collection, and a later
collection assignment can determine the current value.

```py
def outer():
    x = [1,2,3]
    def inner(x:int):
        return x+1
    # snapshot: len-test
    if len(x): # [PLC1802]
        print(x)

def redefined():
    x = 123
    x = [1, 2, 3]
    # snapshot: len-test
    if len(x): # this should be addressed
        print(x)

```

```snapshot
error[PLC1802]: `len(x)` used as condition without comparison
   --> src/mdtest_snippet.py:233:8
    |
233 |     if len(x): # [PLC1802]
    |        ^^^^^^
help: Remove `len`
    |
232 |     # snapshot: len-test
    -     if len(x): # [PLC1802]
233 +     if x: # [PLC1802]
234 |         print(x)
    |


error[PLC1802]: `len(x)` used as condition without comparison
   --> src/mdtest_snippet.py:240:8
    |
240 |     if len(x): # this should be addressed
    |        ^^^^^^
help: Remove `len`
    |
239 |     # snapshot: len-test
    -     if len(x): # this should be addressed
240 +     if x: # this should be addressed
241 |         print(x)
    |
```

An explicitly global binding is excluded, while the locally assigned collection in the following
conditional is reported.

```py
global_seq = [1, 2, 3]

def i():
    global global_seq
    if len(global_seq): # ok
        print(global_seq)

def j():
    if False:
        x = [1, 2, 3]
    # error: 8 [len-test] "`len(x)` used as condition without comparison"
    if len(x): # [PLC1802]
        print(x)

```

Recognized builtin results such as `ascii` and `sorted` can be used as conditions directly
([#14690](https://github.com/astral-sh/ruff/issues/14690)).

```py
# snapshot: len-test
bool(len(ascii(1)))
# snapshot: len-test
bool(len(sorted("")))

```

```snapshot
error[PLC1802]: `len(ascii(1))` used as condition without comparison
   --> src/mdtest_snippet.py:258:6
    |
258 | bool(len(ascii(1)))
    |      ^^^^^^^^^^^^^
help: Remove `len`
    |
257 | # snapshot: len-test
    - bool(len(ascii(1)))
258 + bool(ascii(1))
259 | # snapshot: len-test
    |


error[PLC1802]: `len(sorted(""))` used as condition without comparison
   --> src/mdtest_snippet.py:260:6
    |
260 | bool(len(sorted("")))
    |      ^^^^^^^^^^^^^^^
help: Remove `len`
    |
259 | # snapshot: len-test
    - bool(len(sorted("")))
260 + bool(sorted(""))
261 |
    |
```

A parenthesized `len` callee is rewritten with the spacing needed by the `if` statement
([#18811](https://github.com/astral-sh/ruff/issues/18811)).

```py
fruits = []
# snapshot: len-test
if(len)(fruits):
    ...

```

```snapshot
error[PLC1802]: `len(fruits)` used as condition without comparison
   --> src/mdtest_snippet.py:264:3
    |
264 | if(len)(fruits):
    |   ^^^^^^^^^^^^^
help: Remove `len`
    |
263 | # snapshot: len-test
    - if(len)(fruits):
264 + if fruits:
265 |     ...
    |
```

Removing a comment inside a multiline call makes the fix unsafe
([#18812](https://github.com/astral-sh/ruff/issues/18812)).

```py
fruits = []
# snapshot: len-test
if len(
    fruits  # comment
):
    ...

```

```snapshot
error[PLC1802]: `len(fruits)` used as condition without comparison
   --> src/mdtest_snippet.py:269:4
    |
269 |   if len(
    |  ____^
270 | |     fruits  # comment
271 | | ):
    | |_^
help: Remove `len`
    |
268 | # snapshot: len-test
    - if len(
    -     fruits  # comment
    - ):
269 + if fruits:
270 |     ...
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
