# `yield-in-for-loop` (`UP028`)

```toml
target-version = "py315"
lint.select = ["UP028"]
```

## Delegating iteration

<!-- fmt:off -->

A generator that yields each loop target unchanged can use `yield from`. Ruff marks the rewrite
unsafe because delegation can expose additional generator methods.

```py
def f():
    # snapshot: yield-in-for-loop
    for x in y:
        yield x


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
 --> src/mdtest_snippet.py:3:5
  |
3 | /     for x in y:
4 | |         yield x
  | |_______________^
help: Replace with `yield from`
  |
2 |     # snapshot: yield-in-for-loop
  -     for x in y:
  -         yield x
3 +     yield from y
4 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Unpacked targets are recognized when the yielded tuple keeps the same order.

```py
def g():
    # snapshot: yield-in-for-loop
    for x, y in z:
        yield (x, y)


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:9:5
   |
 9 | /     for x, y in z:
10 | |         yield (x, y)
   | |____________________^
help: Replace with `yield from`
   |
8  |     # snapshot: yield-in-for-loop
   -     for x, y in z:
   -         yield (x, y)
9  +     yield from z
10 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Literal iterables and comprehensions are handled in the same way.

```py
def h():
    # snapshot: yield-in-for-loop
    for x in [1, 2, 3]:
        yield x


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:15:5
   |
15 | /     for x in [1, 2, 3]:
16 | |         yield x
   | |_______________^
help: Replace with `yield from`
   |
14 |     # snapshot: yield-in-for-loop
   -     for x in [1, 2, 3]:
   -         yield x
15 +     yield from [1, 2, 3]
16 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
def i():
    # snapshot: yield-in-for-loop
    for x in {x for x in y}:
        yield x


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:21:5
   |
21 | /     for x in {x for x in y}:
22 | |         yield x
   | |_______________^
help: Replace with `yield from`
   |
20 |     # snapshot: yield-in-for-loop
   -     for x in {x for x in y}:
   -         yield x
21 +     yield from {x for x in y}
22 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
def j():
    # snapshot: yield-in-for-loop
    for x in (1, 2, 3):
        yield x


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:27:5
   |
27 | /     for x in (1, 2, 3):
28 | |         yield x
   | |_______________^
help: Replace with `yield from`
   |
26 |     # snapshot: yield-in-for-loop
   -     for x in (1, 2, 3):
   -         yield x
27 +     yield from (1, 2, 3)
28 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Dictionary iteration and nested literal iterables are recognized as well.

```py
def k():
    # snapshot: yield-in-for-loop
    for x, y in {3: "x", 6: "y"}:
        yield x, y


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:33:5
   |
33 | /     for x, y in {3: "x", 6: "y"}:
34 | |         yield x, y
   | |__________________^
help: Replace with `yield from`
   |
32 |     # snapshot: yield-in-for-loop
   -     for x, y in {3: "x", 6: "y"}:
   -         yield x, y
33 +     yield from {3: "x", 6: "y"}
34 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The unsafe rewrite carries comments on the iterable and yielded value forward, but can discard
comments attached to the removed loop syntax.

```py
def f():  # Comment one\n'
    # Comment two\n'
    # snapshot: yield-in-for-loop
    for x, y in {  # Comment three\n'
        3: "x",  # Comment four\n'
        # Comment five\n'
        6: "y",  # Comment six\n'
    }:  # Comment seven\n'
        # Comment eight\n'
        yield x, y  # Comment nine\n'
        # Comment ten',

```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:40:5
   |
40 | /     for x, y in {  # Comment three\n'
41 | |         3: "x",  # Comment four\n'
42 | |         # Comment five\n'
43 | |         6: "y",  # Comment six\n'
44 | |     }:  # Comment seven\n'
45 | |         # Comment eight\n'
46 | |         yield x, y  # Comment nine\n'
   | |__________________^
help: Replace with `yield from`
   |
39 |     # snapshot: yield-in-for-loop
   -     for x, y in {  # Comment three\n'
40 +     yield from {  # Comment three\n'
41 |         3: "x",  # Comment four\n'
42 |         # Comment five\n'
43 |         6: "y",  # Comment six\n'
   -     }:  # Comment seven\n'
   -         # Comment eight\n'
   -         yield x, y  # Comment nine\n'
44 +     }  # Comment nine\n'
45 |         # Comment ten',
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

def f():
    # snapshot: yield-in-for-loop
    for x, y in [{3: (3, [44, "long ss"]), 6: "y"}]:
        yield x, y


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:52:5
   |
52 | /     for x, y in [{3: (3, [44, "long ss"]), 6: "y"}]:
53 | |         yield x, y
   | |__________________^
help: Replace with `yield from`
   |
51 |     # snapshot: yield-in-for-loop
   -     for x, y in [{3: (3, [44, "long ss"]), 6: "y"}]:
   -         yield x, y
52 +     yield from [{3: (3, [44, "long ss"]), 6: "y"}]
53 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The iterable can also be a call.

```py
def f():
    # snapshot: yield-in-for-loop
    for x, y in z():
        yield x, y

```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:58:5
   |
58 | /     for x, y in z():
59 | |         yield x, y
   | |__________________^
help: Replace with `yield from`
   |
57 |     # snapshot: yield-in-for-loop
   -     for x, y in z():
   -         yield x, y
58 +     yield from z()
59 |
   |
note: This is an unsafe fix and may change runtime behavior
```

In a nested generator, the comment before the loop remains, and the yielded value’s trailing
comment moves to the delegation. The intervening body comment is discarded.

```py
def f():
    def func():
        # This comment is preserved\n'
        # snapshot: yield-in-for-loop
        for x, y in z():  # Comment one\n'
            # Comment two\n'
            yield x, y  # Comment three\n'
            # Comment four\n'
# Comment\n'
def g():
    print(3)

```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:65:9
   |
65 | /         for x, y in z():  # Comment one\n'
66 | |             # Comment two\n'
67 | |             yield x, y  # Comment three\n'
   | |______________________^
help: Replace with `yield from`
   |
64 |         # snapshot: yield-in-for-loop
   -         for x, y in z():  # Comment one\n'
   -             # Comment two\n'
   -             yield x, y  # Comment three\n'
65 +         yield from z()  # Comment three\n'
66 |             # Comment four\n'
   |
note: This is an unsafe fix and may change runtime behavior
```

A later use of the first target prevents its loop from being rewritten, but a second independent
loop can still be delegated.

```py

def f():
    for x in y:
        yield x
    # snapshot: yield-in-for-loop
    for z in x:
        yield z


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:78:5
   |
78 | /     for z in x:
79 | |         yield z
   | |_______________^
help: Replace with `yield from`
   |
77 |     # snapshot: yield-in-for-loop
   -     for z in x:
   -         yield z
78 +     yield from x
79 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Assigning a new value to the target after the loop does not require its previous value.

```py
def f():
    # snapshot: yield-in-for-loop
    for x, y in z():
        yield x, y
    x = 1


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:84:5
   |
84 | /     for x, y in z():
85 | |         yield x, y
   | |__________________^
help: Replace with `yield from`
   |
83 |     # snapshot: yield-in-for-loop
   -     for x, y in z():
   -         yield x, y
84 +     yield from z()
85 |     x = 1
   |
note: This is an unsafe fix and may change runtime behavior
```

A parenthesized multiline iterable retains its grouping.

```py
# Regression test for: https://github.com/astral-sh/ruff/issues/7103
def _serve_method(fn):
    # snapshot: yield-in-for-loop
    for h in (
        TaggedText.from_file(args.input)
            .markup(highlight=args.region)
    ):
        yield h


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
  --> src/mdtest_snippet.py:92:5
   |
92 | /     for h in (
93 | |         TaggedText.from_file(args.input)
94 | |             .markup(highlight=args.region)
95 | |     ):
96 | |         yield h
   | |_______________^
help: Replace with `yield from`
   |
91 |     # snapshot: yield-in-for-loop
   -     for h in (
92 +     yield from (
93 |         TaggedText.from_file(args.input)
94 |             .markup(highlight=args.region)
   -     ):
   -         yield h
95 +     )
96 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Consecutive loops that both bind the same target are left unchanged.

```py
def f():
    for x in (1, 2, 3):
        yield x
    # Shadowing with another loop
    for x in (1, 2, 3):
        yield x


```

A later exception, context-manager, or annotation binding can replace the target without reading
its old value.

```py
# UP028: The exception binding is not a reference to the loop variable
def f():
    # snapshot: yield-in-for-loop
    for x in (1, 2, 3):
        yield x
    # Shadowing with an `except`
    try:
        pass
    except Exception as x:
        pass


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
   --> src/mdtest_snippet.py:110:5
    |
110 | /     for x in (1, 2, 3):
111 | |         yield x
    | |_______________^
help: Replace with `yield from`
    |
109 |     # snapshot: yield-in-for-loop
    -     for x in (1, 2, 3):
    -         yield x
110 +     yield from (1, 2, 3)
111 |     # Shadowing with an `except`
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# UP028: The context binding is not a reference to the loop variable
def f():
    # snapshot: yield-in-for-loop
    for x in (1, 2, 3):
        yield x
    # Shadowing with `with`
    with contextlib.nullcontext() as x:
        pass



```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
   --> src/mdtest_snippet.py:122:5
    |
122 | /     for x in (1, 2, 3):
123 | |         yield x
    | |_______________^
help: Replace with `yield from`
    |
121 |     # snapshot: yield-in-for-loop
    -     for x in (1, 2, 3):
    -         yield x
122 +     yield from (1, 2, 3)
123 |     # Shadowing with `with`
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# UP028: The type annotation binding is not a reference to the loop variable
def f():
    # snapshot: yield-in-for-loop
    for x in (1, 2, 3):
        yield x
    # Shadowing with a type annotation
    x: int


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
   --> src/mdtest_snippet.py:133:5
    |
133 | /     for x in (1, 2, 3):
134 | |         yield x
    | |_______________^
help: Replace with `yield from`
    |
132 |     # snapshot: yield-in-for-loop
    -     for x in (1, 2, 3):
    -         yield x
133 +     yield from (1, 2, 3)
134 |     # Shadowing with a type annotation
    |
note: This is an unsafe fix and may change runtime behavior
```

Deleting the target requires the value to remain bound, so that loop is not reported.

```py
# OK: The `del` statement requires the loop variable to exist
def f():
    for x in (1, 2, 3):
        yield x
    # Shadowing with `del`
    del x


```

Several exception bindings can independently replace a previous target.

```py
# UP028: The exception bindings are not a reference to the loop variable
def f():
    # snapshot: yield-in-for-loop
    for x in (1, 2, 3):
        yield x
    # Shadowing with multiple `except` blocks
    try:
        pass
    except Exception as x:
        pass
    try:
        pass
    except Exception as x:
        pass


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
   --> src/mdtest_snippet.py:150:5
    |
150 | /     for x in (1, 2, 3):
151 | |         yield x
    | |_______________^
help: Replace with `yield from`
    |
149 |     # snapshot: yield-in-for-loop
    -     for x in (1, 2, 3):
    -         yield x
150 +     yield from (1, 2, 3)
151 |     # Shadowing with multiple `except` blocks
    |
note: This is an unsafe fix and may change runtime behavior
```

Repeated deletion, or a read before rebinding, prevents the rewrite.

```py
# OK: The `del` statement requires the loop variable to exist
def f():
    for x in (1, 2, 3):
        yield x
    # Shadowing with multiple `del` statements
    del x
    del x


```

```py
# OK: The `print` call requires the loop variable to exist
def f():
    for x in (1, 2, 3):
        yield x
    # Shadowing with a reference and non-reference binding
    print(x)
    try:
        pass
    except Exception as x:
        pass


```

A one-element tuple iterable keeps its comma.

```py
# https://github.com/astral-sh/ruff/issues/15540
def f():
    # snapshot: yield-in-for-loop
    for a in 1,:
        yield a


```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
   --> src/mdtest_snippet.py:187:5
    |
187 | /     for a in 1,:
188 | |         yield a
    | |_______________^
help: Replace with `yield from`
    |
186 |     # snapshot: yield-in-for-loop
    -     for a in 1,:
    -         yield a
187 +     yield from (1,)
188 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Global and nonlocal loop targets are reported without a fix.

```py
SOME_GLOBAL = None

def f(iterable):
    global SOME_GLOBAL

    # snapshot: yield-in-for-loop
    for SOME_GLOBAL in iterable:
        yield SOME_GLOBAL

    some_non_local = None

    def g():
        nonlocal some_non_local

        # snapshot: yield-in-for-loop
        for some_non_local in iterable:
            yield some_non_local

```

```snapshot
error[UP028]: Replace `yield` over `for` loop with `yield from`
   --> src/mdtest_snippet.py:197:5
    |
197 | /     for SOME_GLOBAL in iterable:
198 | |         yield SOME_GLOBAL
    | |_________________________^
help: Replace with `yield from`


error[UP028]: Replace `yield` over `for` loop with `yield from`
   --> src/mdtest_snippet.py:206:9
    |
206 | /         for some_non_local in iterable:
207 | |             yield some_non_local
    | |________________________________^
help: Replace with `yield from`
```

<!-- fmt:on -->

## Loops that cannot delegate

<!-- fmt:off -->

A loop is left unchanged when it yields nothing, a different value, an incomplete target tuple, a
reordered tuple, or an augmented tuple.

```py
# OK
def f():
    for x in z:
        yield


def f():
    for x in z:
        yield y


def f():
    for x, y in z:
        yield x


def f():
    for x, y in z:
        yield y


def f():
    for a, b in z:
        yield x, y


def f():
    for x, y in z:
        yield y, x


def f():
    for x, y, c in z:
        yield x, y

```

A body with another statement, or a loop with an `else` clause, is not converted.

```py

def f():
    for x in z:
        x = 22
        yield x


def f():
    for x in z:
        yield x
    else:
        print("boom!")


```

A later direct or nested reference still needs the loop target to be bound.

```py
def f():
    for x in range(5):
        yield x
    print(x)


def f():
    def g():
        print(x)

    for x in range(5):
        yield x
    g()


def f():
    def g():
        def h():
            print(x)

        return h

    for x in range(5):
        yield x
    g()()


```

Deletion and asynchronous generators are excluded too; an earlier read of the target can also
prevent the rewrite.

```py
def f(x):
    for x in y:
        yield x
    del x


async def f():
    for x in y:
        yield x


def f():
    x = 1
    print(x)
    for x in y:
        yield x


```

Reads through lambdas or methods in a nested class count as uses of the target.

```py
def f():
    for x in y:
        yield x
    print(x)


def f():
    for x in y:
        yield x
    z = lambda: x


def f():
    for x in y:
        yield x

    class C:
        def __init__(self):
            print(x)


```

Yielding a larger expression or tuple is not delegation of the original target.

```py
def f():
    for x in y:
        yield x, x + 1


def f():
    for x, y in z:
        yield x, y, x + y


```

Assigning to a separate global or nonlocal before yielding does not match the loop target.

```py
def f():
    global some_global

    for element in iterable:
        some_global = element
        yield some_global


def f():
    some_nonlocal = 1

    def g():
        nonlocal some_nonlocal

        for element in iterable:
            some_nonlocal = element
            yield some_nonlocal

```

<!-- fmt:on -->
