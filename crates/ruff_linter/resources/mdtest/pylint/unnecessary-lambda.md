# `unnecessary-lambda` (`PLW0108`)

```toml
target-version = "py315"
lint.select = ["PLW0108"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Forwarding calls through lambdas

<!-- fmt:off -->

A lambda that simply forwards its parameters to a callable may be replaced by that callable. Ruff
marks the fix unsafe; trailing comments remain.

```py
# snapshot: unnecessary-lambda
_ = lambda: print()  # [unnecessary-lambda]
# snapshot: unnecessary-lambda
_ = lambda x, y: min(x, y) # [unnecessary-lambda]

```

```snapshot
error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
 --> src/mdtest_snippet.py:2:5
  |
2 | _ = lambda: print()  # [unnecessary-lambda]
  |     ^^^^^^^^^^^^^^^
help: Inline function call
  |
1 | # snapshot: unnecessary-lambda
  - _ = lambda: print()  # [unnecessary-lambda]
2 + _ = print  # [unnecessary-lambda]
3 | # snapshot: unnecessary-lambda
  |
note: This is an unsafe fix and may change runtime behavior


error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
 --> src/mdtest_snippet.py:4:5
  |
4 | _ = lambda x, y: min(x, y) # [unnecessary-lambda]
  |     ^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
  |
3 | # snapshot: unnecessary-lambda
  - _ = lambda x, y: min(x, y) # [unnecessary-lambda]
4 + _ = min # [unnecessary-lambda]
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The forwarding check handles positional and keyword variadics, alone or alongside ordinary
parameters.

```py
# snapshot: unnecessary-lambda
_ = lambda *args: f(*args) # [unnecessary-lambda]
# snapshot: unnecessary-lambda
_ = lambda **kwargs: f(**kwargs) # [unnecessary-lambda]
# snapshot: unnecessary-lambda
_ = lambda *args, **kwargs: f(*args, **kwargs) # [unnecessary-lambda]
# snapshot: unnecessary-lambda
_ = lambda x, y, z, *args, **kwargs: f(x, y, z, *args, **kwargs) # [unnecessary-lambda]

```

```snapshot
error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
 --> src/mdtest_snippet.py:7:5
  |
7 | _ = lambda *args: f(*args) # [unnecessary-lambda]
  |     ^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
  |
6 | # snapshot: unnecessary-lambda
  - _ = lambda *args: f(*args) # [unnecessary-lambda]
7 + _ = f # [unnecessary-lambda]
8 | # snapshot: unnecessary-lambda
  |
note: This is an unsafe fix and may change runtime behavior


error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
 --> src/mdtest_snippet.py:9:5
  |
9 | _ = lambda **kwargs: f(**kwargs) # [unnecessary-lambda]
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
   |
8  | # snapshot: unnecessary-lambda
   - _ = lambda **kwargs: f(**kwargs) # [unnecessary-lambda]
9  + _ = f # [unnecessary-lambda]
10 | # snapshot: unnecessary-lambda
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
  --> src/mdtest_snippet.py:11:5
   |
11 | _ = lambda *args, **kwargs: f(*args, **kwargs) # [unnecessary-lambda]
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
   |
10 | # snapshot: unnecessary-lambda
   - _ = lambda *args, **kwargs: f(*args, **kwargs) # [unnecessary-lambda]
11 + _ = f # [unnecessary-lambda]
12 | # snapshot: unnecessary-lambda
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
  --> src/mdtest_snippet.py:13:5
   |
13 | _ = lambda x, y, z, *args, **kwargs: f(x, y, z, *args, **kwargs) # [unnecessary-lambda]
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
   |
12 | # snapshot: unnecessary-lambda
   - _ = lambda x, y, z, *args, **kwargs: f(x, y, z, *args, **kwargs) # [unnecessary-lambda]
13 + _ = f # [unnecessary-lambda]
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The replacement may itself be a call returning another callable.

```py
# snapshot: unnecessary-lambda
_ = lambda x: f(lambda x: x)(x) # [unnecessary-lambda]
# error: 5 [unnecessary-lambda] "Lambda may be unnecessary; consider inlining inner function"
_ = lambda x, y: f(lambda x, y: x + y)(x, y) # [unnecessary-lambda]

```

```snapshot
error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
  --> src/mdtest_snippet.py:16:5
   |
16 | _ = lambda x: f(lambda x: x)(x) # [unnecessary-lambda]
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
   |
15 | # snapshot: unnecessary-lambda
   - _ = lambda x: f(lambda x: x)(x) # [unnecessary-lambda]
16 + _ = f(lambda x: x) # [unnecessary-lambda]
17 | # error: 5 [unnecessary-lambda] "Lambda may be unnecessary; consider inlining inner function"
   |
note: This is an unsafe fix and may change runtime behavior
```

A default parameter, a non-call body, or a chained method call is not reported.

```py
_ = lambda x=42: print(x)

_ = lambda x: x

_ = lambda: chained().call()

```

Variadic parameters must be forwarded under the matching name.

```py
_ = lambda **kwargs: f()

_ = lambda **kwargs: f(**dict([('forty-two', 42)]))

_ = lambda **kwargs: f(**{1: 2})

_ = lambda *args: f()

_ = lambda *args: f(*list([3, 4]))
_ = lambda *args: f(*[3, 4])

```

Missing, reordered, shortened, or mismatched arguments are accepted by this check.

```py
_ = lambda x: f()
_ = lambda *x: f()
_ = lambda **x: f()

_ = lambda x, y: f(x)

_ = lambda x, y: f(y, x)

_ = lambda x: f(y)

```

Calls that depend on the lambda parameter as a callee, capture it in a nested lambda, or supply
additional keywords are not rewritten.

```py
_ = lambda x: x(x)
_ = lambda x, y: x(x, y)
_ = lambda x: z(lambda y: x + y)(x)

_ = lambda *args: f(*args, y=1)
_ = lambda *args: f(*args, y=x)

```

An assignment expression producing the callable can still be fixed; a more complex expression that
also rebinds the parameter is diagnosed without a fix
([#18675](https://github.com/astral-sh/ruff/issues/18675)).

```py
# snapshot: unnecessary-lambda
_ = lambda x: (string := str)(x)
# snapshot: unnecessary-lambda
_ = lambda x: ((x := 1) and str)(x)

```

```snapshot
error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
  --> src/mdtest_snippet.py:55:5
   |
55 | _ = lambda x: (string := str)(x)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
   |
54 | # snapshot: unnecessary-lambda
   - _ = lambda x: (string := str)(x)
55 + _ = (string := str)
56 | # snapshot: unnecessary-lambda
   |
note: This is an unsafe fix and may change runtime behavior


error[PLW0108]: Lambda may be unnecessary; consider inlining inner function
  --> src/mdtest_snippet.py:57:5
   |
57 | _ = lambda x: ((x := 1) and str)(x)
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Inline function call
```

<!-- fmt:on -->
