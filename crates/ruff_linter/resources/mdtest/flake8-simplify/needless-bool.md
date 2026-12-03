# `needless-bool` (`SIM103`)

```toml
target-version = "py315"
lint.select = ["SIM103"]
```

## Return the condition

When both branches return opposite Boolean literals, the unsafe fix returns the condition
directly, wrapping it in `bool` when needed.

<!-- fmt:off -->

```py
def f():
    # snapshot: needless-bool
    if a:
        return True
    else:
        return False


def f():
    # snapshot: needless-bool
    if a == b:
        return True
    else:
        return False

```

```snapshot
error[SIM103]: Return the condition `bool(a)` directly
 --> src/mdtest_snippet.py:3:5
  |
3 | /     if a:
4 | |         return True
5 | |     else:
6 | |         return False
  | |____________________^
help: Replace with `return bool(a)`
  |
2 |     # snapshot: needless-bool
  -     if a:
  -         return True
  -     else:
  -         return False
3 +     return bool(a)
4 |
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `a == b` directly
  --> src/mdtest_snippet.py:11:5
   |
11 | /     if a == b:
12 | |         return True
13 | |     else:
14 | |         return False
   | |____________________^
help: Replace with `return a == b`
   |
10 |     # snapshot: needless-bool
   -     if a == b:
   -         return True
   -     else:
   -         return False
11 +     return a == b
12 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

The same rewrite applies to an `elif` or an `if` nested in an `else` branch.

<!-- fmt:off -->

```py
def f():
    if a:
        return 1
    # snapshot: needless-bool
    elif b:
        return True
    else:
        return False


def f():
    if a:
        return 1
    else:
        # snapshot: needless-bool
        if b:
            return True
        else:
            return False

```

```snapshot
error[SIM103]: Return the condition `bool(b)` directly
  --> src/mdtest_snippet.py:20:5
   |
20 | /     elif b:
21 | |         return True
22 | |     else:
23 | |         return False
   | |____________________^
help: Replace with `return bool(b)`
   |
19 |     # snapshot: needless-bool
   -     elif b:
   -         return True
   -     else:
   -         return False
20 +     return bool(b)
21 |
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `bool(b)` directly
  --> src/mdtest_snippet.py:31:9
   |
31 | /         if b:
32 | |             return True
33 | |         else:
34 | |             return False
   | |________________________^
help: Replace with `return bool(b)`
   |
30 |         # snapshot: needless-bool
   -         if b:
   -             return True
   -         else:
   -             return False
31 +         return bool(b)
32 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

A branch with another statement or a non-Boolean return value is not rewritten.

<!-- fmt:off -->

```py
def f():
    # OK
    if a:
        foo()
        return True
    else:
        return False


def f():
    # OK
    if a:
        return "foo"
    else:
        return False

```

<!-- fmt:on -->

Reversing the returned literals negates the condition. Identical returned values do not match.

<!-- fmt:off -->

```py
def f():
    # snapshot: needless-bool
    if a:
        return False
    else:
        return True


def f():
    # OK
    if a:
        return False
    else:
        return False


def f():
    # OK
    if a:
        return True
    else:
        return True

```

```snapshot
error[SIM103]: Return the condition `not a` directly
  --> src/mdtest_snippet.py:54:5
   |
54 | /     if a:
55 | |         return False
56 | |     else:
57 | |         return True
   | |___________________^
help: Replace with `return not a`
   |
53 |     # snapshot: needless-bool
   -     if a:
   -         return False
   -     else:
   -         return True
54 +     return not a
55 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Shadowed bool

If the builtin `bool` is shadowed, a condition that would need wrapping is reported without a fix.

<!-- fmt:off -->

```py
def f():
    def bool():
        return False
    # snapshot: needless-bool
    if a:
        return True
    else:
        return False

```

```snapshot
error[SIM103]: Return the condition directly
 --> src/mdtest_snippet.py:5:5
  |
5 | /     if a:
6 | |         return True
7 | |     else:
8 | |         return False
  | |____________________^
help: Inline condition
```

<!-- fmt:on -->

Negating a compound condition retains the necessary parentheses.

<!-- fmt:off -->

```py
def f():
    # snapshot: needless-bool
    if keys is not None and notice.key not in keys:
        return False
    else:
        return True

```

```snapshot
error[SIM103]: Return the condition `not (keys is not None and notice.key not in keys)` directly
  --> src/mdtest_snippet.py:12:5
   |
12 | /     if keys is not None and notice.key not in keys:
13 | |         return False
14 | |     else:
15 | |         return True
   | |___________________^
help: Replace with `return not (keys is not None and notice.key not in keys)`
   |
11 |     # snapshot: needless-bool
   -     if keys is not None and notice.key not in keys:
   -         return False
   -     else:
   -         return True
12 +     return not (keys is not None and notice.key not in keys)
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Fall-through returns

An unconditional return after the `if` can serve as the opposite branch.

<!-- fmt:off -->

```py
def f():
    # snapshot: needless-bool
    if a:
        return True
    return False


def f():
    # snapshot: needless-bool
    if a:
        return False
    return True

```

```snapshot
error[SIM103]: Return the condition `bool(a)` directly
 --> src/mdtest_snippet.py:3:5
  |
3 | /     if a:
4 | |         return True
5 | |     return False
  | |________________^
help: Replace with `return bool(a)`
  |
2 |     # snapshot: needless-bool
  -     if a:
  -         return True
  -     return False
3 +     return bool(a)
4 |
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `not a` directly
  --> src/mdtest_snippet.py:10:5
   |
10 | /     if a:
11 | |         return False
12 | |     return True
   | |_______________^
help: Replace with `return not a`
   |
9  |     # snapshot: needless-bool
   -     if a:
   -         return False
   -     return True
10 +     return not a
11 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Comparison and membership operators are inverted when possible; negating an already negated
comparison removes the `not`.

<!-- fmt:off -->

```py
def f():
    # snapshot: needless-bool
    if not 10 < a:
        return False
    return True


def f():
    # snapshot: needless-bool
    if 10 < a:
        return False
    return True


def f():
    # snapshot: needless-bool
    if 10 in a:
        return False
    return True


def f():
    # snapshot: needless-bool
    if 10 not in a:
        return False
    return True

```

```snapshot
error[SIM103]: Return the condition `10 < a` directly
  --> src/mdtest_snippet.py:16:5
   |
16 | /     if not 10 < a:
17 | |         return False
18 | |     return True
   | |_______________^
help: Replace with `return 10 < a`
   |
15 |     # snapshot: needless-bool
   -     if not 10 < a:
   -         return False
   -     return True
16 +     return 10 < a
17 |
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `not 10 < a` directly
  --> src/mdtest_snippet.py:23:5
   |
23 | /     if 10 < a:
24 | |         return False
25 | |     return True
   | |_______________^
help: Replace with `return not 10 < a`
   |
22 |     # snapshot: needless-bool
   -     if 10 < a:
   -         return False
   -     return True
23 +     return not 10 < a
24 |
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `10 not in a` directly
  --> src/mdtest_snippet.py:30:5
   |
30 | /     if 10 in a:
31 | |         return False
32 | |     return True
   | |_______________^
help: Replace with `return 10 not in a`
   |
29 |     # snapshot: needless-bool
   -     if 10 in a:
   -         return False
   -     return True
30 +     return 10 not in a
31 |
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `10 in a` directly
  --> src/mdtest_snippet.py:37:5
   |
37 | /     if 10 not in a:
38 | |         return False
39 | |     return True
   | |_______________^
help: Replace with `return 10 in a`
   |
36 |     # snapshot: needless-bool
   -     if 10 not in a:
   -         return False
   -     return True
37 +     return 10 in a
38 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Identity and equality operators are inverted in the same way.

<!-- fmt:off -->

```py
def f():
    # snapshot: needless-bool
    if a is 10:
        return False
    return True


def f():
    # snapshot: needless-bool
    if a is not 10:
        return False
    return True


def f():
    # snapshot: needless-bool
    if a == 10:
        return False
    return True


def f():
    # snapshot: needless-bool
    if a != 10:
        return False
    return True

```

```snapshot
error[SIM103]: Return the condition `a is not 10` directly
  --> src/mdtest_snippet.py:43:5
   |
43 | /     if a is 10:
44 | |         return False
45 | |     return True
   | |_______________^
help: Replace with `return a is not 10`
   |
42 |     # snapshot: needless-bool
   -     if a is 10:
   -         return False
   -     return True
43 +     return a is not 10
44 |
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `a is 10` directly
  --> src/mdtest_snippet.py:50:5
   |
50 | /     if a is not 10:
51 | |         return False
52 | |     return True
   | |_______________^
help: Replace with `return a is 10`
   |
49 |     # snapshot: needless-bool
   -     if a is not 10:
   -         return False
   -     return True
50 +     return a is 10
51 |
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `a != 10` directly
  --> src/mdtest_snippet.py:57:5
   |
57 | /     if a == 10:
58 | |         return False
59 | |     return True
   | |_______________^
help: Replace with `return a != 10`
   |
56 |     # snapshot: needless-bool
   -     if a == 10:
   -         return False
   -     return True
57 +     return a != 10
58 |
   |
note: This is an unsafe fix and may change runtime behavior


error[SIM103]: Return the condition `a == 10` directly
  --> src/mdtest_snippet.py:64:5
   |
64 | /     if a != 10:
65 | |         return False
66 | |     return True
   | |_______________^
help: Replace with `return a == 10`
   |
63 |     # snapshot: needless-bool
   -     if a != 10:
   -         return False
   -     return True
64 +     return a == 10
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
