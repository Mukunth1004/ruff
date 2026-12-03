# `implicit-return` (`RET503`)

```toml
target-version = "py315"
lint.select = ["RET503"]
```

## Fallthrough paths

A value-returning function with a path that reaches its end gets an unsafe fix inserting `return None`. A trailing comment stays after the inserted statement.

```py
# snapshot: implicit-return
def x(y):
    if not y:
        return 1
    # trailing comment
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
 --> src/mdtest_snippet.py:2:1
  |
2 | / def x(y):
3 | |     if not y:
4 | |         return 1
  | |________________^
help: Add explicit `return` statement
  |
4 |         return 1
5 +     return None
6 |     # trailing comment
  |
note: This is an unsafe fix and may change runtime behavior
```

The same check recognizes a value returned from the `else` branch.

```py
# snapshot: implicit-return
def x(y):
    if not y:
        print()  # trailing comment
    else:
        return 2
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:7:1
   |
 7 | / def x(y):
 8 | |     if not y:
 9 | |         print()  # trailing comment
10 | |     else:
11 | |         return 2
   | |________________^
help: Add explicit `return` statement
   |
11 |         return 2
12 +     return None
13 | # snapshot: implicit-return
   |
note: This is an unsafe fix and may change runtime behavior
```

It also recognizes a normal statement after a conditional return.

```py
# snapshot: implicit-return
def x(y):
    if not y:
        return 1

    print()  # trailing comment
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:13:1
   |
13 | / def x(y):
14 | |     if not y:
15 | |         return 1
16 | |
17 | |     print()  # trailing comment
   | |___________^
help: Add explicit `return` statement
   |
17 |     print()  # trailing comment
18 +     return None
19 | # snapshot: implicit-return
   |
note: This is an unsafe fix and may change runtime behavior
```

A loop may run no iterations, so a value returned only from its body is not enough.

```py
# snapshot: implicit-return
def x(y):
    for i in range(10):
        if i > 10:
            return i
    # trailing comment
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:19:1
   |
19 | / def x(y):
20 | |     for i in range(10):
21 | |         if i > 10:
22 | |             return i
   | |____________________^
help: Add explicit `return` statement
   |
22 |             return i
23 +     return None
24 |     # trailing comment
   |
note: This is an unsafe fix and may change runtime behavior
```

A loop `else` that does not return a value still permits an implicit return.

```py
# snapshot: implicit-return
def x(y):
    for i in range(10):
        if i > 10:
            return i
    else:
        print()  # trailing comment
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:25:1
   |
25 | / def x(y):
26 | |     for i in range(10):
27 | |         if i > 10:
28 | |             return i
29 | |     else:
30 | |         print()  # trailing comment
   | |_______________^
help: Add explicit `return` statement
   |
30 |         print()  # trailing comment
31 +     return None
32 | # snapshot: implicit-return
   |
note: This is an unsafe fix and may change runtime behavior
```

An unresolved callee is not known to terminate control flow.

```py
# snapshot: implicit-return
def func_unknown(x):
    if x > 0:
        return False
    no_such_function()  # trailing comment
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:32:1
   |
32 | / def func_unknown(x):
33 | |     if x > 0:
34 | |         return False
35 | |     no_such_function()  # trailing comment
   | |______________________^
help: Add explicit `return` statement
   |
35 |     no_such_function()  # trailing comment
36 +     return None
37 | # snapshot: implicit-return
   |
note: This is an unsafe fix and may change runtime behavior
```

A known call such as `print` can return, so that path can also fall through.

```py
# snapshot: implicit-return
def func_no_noreturn(x):
    if x > 0:
        return False
    print("", end="")  # trailing comment
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:37:1
   |
37 | / def func_no_noreturn(x):
38 | |     if x > 0:
39 | |         return False
40 | |     print("", end="")  # trailing comment
   | |_____________________^
help: Add explicit `return` statement
   |
40 |     print("", end="")  # trailing comment
41 +     return None
42 | def x(y):
   |
note: This is an unsafe fix and may change runtime behavior
```

A terminal `raise` is accepted.

```py
def x(y):
    if not y:
        return 1
    raise Exception
```

A `while` loop that can finish may still reach the end of the function.

```py
# snapshot: implicit-return
def x(y):
    while i > 0:
        if y > 0:
            return 1
        y += 1
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:46:1
   |
46 | / def x(y):
47 | |     while i > 0:
48 | |         if y > 0:
49 | |             return 1
50 | |         y += 1
   | |______________^
help: Add explicit `return` statement
   |
50 |         y += 1
51 +     return None
52 | def x(y):
   |
note: This is an unsafe fix and may change runtime behavior
```

A sole `return None`, a returning `with` body, and a terminating assertion are accepted.

```py
def x(y):
    return None

def x(y):
    with y:
        return 1

async def function():
    async with thing as foo:
        return foo.bar

def x(y):
    if not y:
        return 1
    assert False, "Sanity check"
```

A `break` can leave a loop without returning a value.

```py
# snapshot: implicit-return
def bar1(x, y, z):
    for i in x:
        if i > y:
            break
        return z
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:67:1
   |
67 | / def bar1(x, y, z):
68 | |     for i in x:
69 | |         if i > y:
70 | |             break
71 | |         return z
   | |________________^
help: Add explicit `return` statement
   |
71 |         return z
72 +     return None
73 | # snapshot: implicit-return
   |
note: This is an unsafe fix and may change runtime behavior
```

Other paths through that loop may return values or `None`.

```py
# snapshot: implicit-return
def bar3(x, y, z):
    for i in x:
        if i > y:
            if z:
                break
        else:
            return z
        return None
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:73:1
   |
73 | / def bar3(x, y, z):
74 | |     for i in x:
75 | |         if i > y:
76 | |             if z:
77 | |                 break
78 | |         else:
79 | |             return z
80 | |         return None
   | |___________________^
help: Add explicit `return` statement
   |
80 |         return None
81 +     return None
82 | # snapshot: implicit-return
   |
note: This is an unsafe fix and may change runtime behavior
```

The same issue can occur around `continue`.

```py
# snapshot: implicit-return
def bar1(x, y, z):
    for i in x:
        if i < y:
            continue
        return z
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:82:1
   |
82 | / def bar1(x, y, z):
83 | |     for i in x:
84 | |         if i < y:
85 | |             continue
86 | |         return z
   | |________________^
help: Add explicit `return` statement
   |
86 |         return z
87 +     return None
88 | # snapshot: implicit-return
   |
note: This is an unsafe fix and may change runtime behavior
```

A conditional `continue` also leaves a path past the loop.

```py
# snapshot: implicit-return
def bar3(x, y, z):
    for i in x:
        if i < y:
            if z:
                continue
        else:
            return z
        return None
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
  --> src/mdtest_snippet.py:88:1
   |
88 | / def bar3(x, y, z):
89 | |     for i in x:
90 | |         if i < y:
91 | |             if z:
92 | |                 continue
93 | |         else:
94 | |             return z
95 | |         return None
   | |___________________^
help: Add explicit `return` statement
   |
95 |         return None
96 +     return None
97 | def prompts(self, foo):
   |
note: This is an unsafe fix and may change runtime behavior
```

A generator is outside this check.

```py
def prompts(self, foo):
    if not foo:
        return []

    for x in foo:
        yield x
        yield x + 1
```

A nested loop can reach the function end after an earlier value return.

```py
# snapshot: implicit-return
def nested(values):
    if not values:
        return False

    for value in values:
        print(value)
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
   --> src/mdtest_snippet.py:104:1
    |
104 | / def nested(values):
105 | |     if not values:
106 | |         return False
107 | |
108 | |     for value in values:
109 | |         print(value)
    | |____________________^
help: Add explicit `return` statement
    |
109 |         print(value)
110 +     return None
111 | def while_true():
    |
note: This is an unsafe fix and may change runtime behavior
```

A `while True` loop with no exit cannot fall through.

```py
def while_true():
    while True:
        if y > 0:
            return 1
        y += 1
```

A match statement with a non-returning case can fall through.

```py
# snapshot: implicit-return
def x(y):
    match y:
        case 0:
            return 1
        case 1:
            print()  # trailing comment
```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
   --> src/mdtest_snippet.py:116:1
    |
116 | / def x(y):
117 | |     match y:
118 | |         case 0:
119 | |             return 1
120 | |         case 1:
121 | |             print()  # trailing comment
    | |___________________^
help: Add explicit `return` statement
    |
121 |             print()  # trailing comment
122 +     return None
123 | def foo(baz: str) -> str:
    |
note: This is an unsafe fix and may change runtime behavior
```

A function that returns its argument directly is accepted.

```py
def foo(baz: str) -> str:
    return baz
```

A `with` body that completes without returning leaves a fallthrough path.

```py
# snapshot: implicit-return
def f():
    if a:
        return b
    else:
        with c:
            d

```

```snapshot
error[RET503]: Missing explicit `return` at the end of function able to return non-`None` value
   --> src/mdtest_snippet.py:125:1
    |
125 | / def f():
126 | |     if a:
127 | |         return b
128 | |     else:
129 | |         with c:
130 | |             d
    | |_____________^
help: Add explicit `return` statement
    |
130 |             d
131 +     return None
    |
note: This is an unsafe fix and may change runtime behavior
```
