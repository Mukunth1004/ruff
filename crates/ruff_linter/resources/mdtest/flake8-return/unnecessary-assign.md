# `unnecessary-assign` (`RET504`)

```toml
lint.select = ["RET504"]
```

RET504 is suppressed only when the assigned name is read in an enclosing `finally` suite, which
runs after the `return`. Reads elsewhere (sibling branches, `except` handlers) don't run after the
`return`, so they don't keep the assignment alive.

## Variable read in the enclosing `finally`

```py
def f():
    out = ""
    try:
        out = foo()
        return out
    except Exception as e:
        out = str(e)
    finally:
        log(out)
```

A closure captured in `finally` reads the name from another scope:

```py
def f():
    try:
        x = foo()
        return x
    finally:
        def _cleanup():
            log(x)
        _cleanup()
```

Outer `finally` reads the name across a nested `try`:

```py
def f():
    x = ""
    try:
        try:
            x = foo()
            return x
        except:
            pass
    finally:
        log(x)
```

The outer `finally` runs after a `return` in an inner `finally`:

```py
def f():
    x = ""
    try:
        try:
            pass
        finally:
            x = foo()
            return x
    finally:
        log(x)
```

The `finally` also runs after a `return` in the `else` clause:

```py
def f():
    try:
        pass
    except Exception:
        pass
    else:
        x = compute()
        return x
    finally:
        log(x)
```

And after a `return` in an `except` handler:

```py
def f():
    try:
        pass
    except Exception:
        x = recover()
        return x
    finally:
        log(x)
```

The assignment may also come from a `with` body inside the `try`:

```py
def f():
    try:
        with open("f") as fh:
            x = fh.read()
        return x
    finally:
        log(x)
```

## Augmented assignment in `finally` reads the name

```py
def f():
    try:
        x = foo()
        return x
    finally:
        x += 1
```

```py
def f():
    try:
        x = foo()
        return x
    finally:
        if cond():
            x += 1
```

## `del` of the name in `finally`

Removing the assignment would leave the name unbound, so `del x` would raise `UnboundLocalError`:

```py
def f():
    try:
        x = foo()
        return x
    finally:
        del x
```

```py
def f():
    try:
        x = foo()
        return x
    finally:
        if cond():
            del x
```

## A read after a `finally` rebind still suppresses

A rebind in `finally` makes the assignment redundant, but distinguishing a rebind that kills the
value from a plain read needs control-flow analysis we don't do here. We conservatively treat the
later read as observing the assignment.

```py
def f():
    try:
        x = foo()
        return x
    finally:
        x = "done"
        log(x)
```

```py
def f():
    try:
        x = foo()
        return x
    finally:
        x: str = "done"
        log(x)
```

```py
def f():
    try:
        x = foo()
        return x
    finally:
        x, _ = ("done", 0)
        log(x)
```

```py
def f():
    try:
        x = foo()
        return x
    finally:
        if cond():
            x = "done"
        log(x)
```

## A read in an `except` handler fires

An `except` handler is an alternative path: if it runs, the `try` assignment never completed, so
removing the assignment doesn't change what the handler reads.

```py
def f():
    result = None
    try:
        result = compute()
        return result  # error: [unnecessary-assign]
    except Exception as e:
        log(result)
```

## `finally` doesn't read the name

```py
def f():
    try:
        x = foo()
        return x  # error: [unnecessary-assign]
    finally:
        log("done")
```

```py
def f():
    try:
        x = foo()
        return x  # error: [unnecessary-assign]
    finally:
        x = "done"
```

## Assignment and return both inside `finally`

```py
def f():
    try:
        pass
    finally:
        x = foo()
        return x  # error: [unnecessary-assign]
```

## `return` in an `except` handler with no later read

```py
def f():
    try:
        entry = fetch()
    except AlreadyExists:
        entry = lookup()
        result = to_dict(entry)
        return result  # error: [unnecessary-assign]
```

## Same name assigned and returned in sibling branches

Each branch's assignment is independently redundant. A later branch reusing the name doesn't
observe an earlier branch's value, so both fire.

```py
def f(cond):
    if cond:
        x = compute()
        return x  # error: [unnecessary-assign]
    else:
        x = other()
        return x  # error: [unnecessary-assign]
```

The same holds when the branches are `try` arms without a `finally`:

```py
def f():
    try:
        x = compute()
        return x  # error: [unnecessary-assign]
    except Exception:
        x = fallback()
        return x  # error: [unnecessary-assign]
```

## Assignments and nearby uses

```toml
target-version = "py315"
lint.select = ["RET504"]
```

A value assigned immediately before returning it has an unsafe fix that inlines the value.

```py
def x():
    a = 1
    return a  # snapshot: unnecessary-assign
```

```snapshot
error[RET504]: Unnecessary assignment to `a` before `return` statement
 --> src/mdtest_snippet.py:3:12
  |
3 |     return a  # snapshot: unnecessary-assign
  |            ^
help: Remove unnecessary assignment
  |
1 | def x():
  -     a = 1
  -     return a  # snapshot: unnecessary-assign
2 +     return 1
3 | def x(y):
  |
note: This is an unsafe fix and may change runtime behavior
```

An intervening read or conditional use keeps the assignment necessary.

```py
def x(y):
    a = 1
    print(a)
    return a

def x():
    a = 1
    if y:
        return a
    a = a + 2
    print(a)
    return a
```

Mutating the assigned object or calling the assigned function prevents inlining.

```py
def x():
    a = {}
    a["b"] = 2
    return a

def x():
    a = []
    a.append(2)
    return a

def x():
    a = lambda x: x
    a()
    return a
```

Unpacking assignments are accepted.

```py
def x():
    b, a = [1, 2]
    return a
```

The value can be updated and read across loop iterations.

```py
def x():
    val = ""
    for i in range(5):
        val = val + str(i)
    return val

def x():
    val = ""
    i = 5
    while i:
        val = val + str(i)
        i = i - x
    return val
```

An intervening function call may have side effects, even when it does not directly use the returned name.

```py
def x():
    a = 1
    print(f"a={a}")
    return a

def x():
    a = 1
    b = 2
    print(b)
    return a

def x():
    a = 1
    print()
    return a
```

A single assignment from a call can be inlined too.

```py
def get_queryset():
    queryset = Model.filter(a=1)
    return queryset  # snapshot: unnecessary-assign
```

```snapshot
error[RET504]: Unnecessary assignment to `queryset` before `return` statement
  --> src/mdtest_snippet.py:63:12
   |
63 |     return queryset  # snapshot: unnecessary-assign
   |            ^^^^^^^^
help: Remove unnecessary assignment
   |
61 | def get_queryset():
   -     queryset = Model.filter(a=1)
   -     return queryset  # snapshot: unnecessary-assign
62 +     return Model.filter(a=1)
63 | def str_to_bool(val):
   |
note: This is an unsafe fix and may change runtime behavior
```

A function argument can be returned directly without diagnosing its earlier conditional use.

```py
def str_to_bool(val):
    if isinstance(val, bool):
        return val
    val = val.strip().lower()
    if val in ("1", "true", "yes"):
        return True

    return False
```

Reassigning that argument immediately before returning it is reported.

```py
def str_to_bool(val):
    if isinstance(val, bool):
        return val
    val = 1
    return val  # snapshot: unnecessary-assign
```

```snapshot
error[RET504]: Unnecessary assignment to `val` before `return` statement
  --> src/mdtest_snippet.py:76:12
   |
76 |     return val  # snapshot: unnecessary-assign
   |            ^^^
help: Remove unnecessary assignment
   |
74 |         return val
   -     val = 1
   -     return val  # snapshot: unnecessary-assign
75 +     return 1
76 | def str_to_bool(val):
   |
note: This is an unsafe fix and may change runtime behavior
```

Returning the original argument without reassigning it is accepted.

```py
def str_to_bool(val):
    if isinstance(val, bool):
        return some_obj
    return val
```

An assignment inside a `with` can be replaced by a return inside that body.

```py
def foo():
    with open("foo.txt", "r") as f:
        x = f.read()
    return x  # snapshot: unnecessary-assign
```

```snapshot
error[RET504]: Unnecessary assignment to `x` before `return` statement
  --> src/mdtest_snippet.py:84:12
   |
84 |     return x  # snapshot: unnecessary-assign
   |            ^
help: Remove unnecessary assignment
   |
82 |     with open("foo.txt", "r") as f:
   -         x = f.read()
   -     return x  # snapshot: unnecessary-assign
83 +         return f.read()
84 | def foo():
   |
note: This is an unsafe fix and may change runtime behavior
```

An intervening use inside or outside the `with` makes the assignment necessary.

```py
def foo():
    with open("foo.txt", "r") as f:
        x = f.read()
        print(x)
    return x

def foo():
    with open("foo.txt", "r") as f:
        x = f.read()
    print(x)
    return x

```
