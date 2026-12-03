# `unnecessary-comprehension-in-call` (`C419`)

```toml
target-version = "py315"
lint.select = ["C419"]
```

## Short-circuiting calls

A list comprehension passed to `any` or `all` can be replaced with a generator.

```py
# snapshot: unnecessary-comprehension-in-call
any([x.id for x in bar])
# snapshot: unnecessary-comprehension-in-call
all([x.id for x in bar])
```

```snapshot
error[C419]: Unnecessary list comprehension
 --> src/mdtest_snippet.py:2:5
  |
2 | any([x.id for x in bar])
  |     ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
1 | # snapshot: unnecessary-comprehension-in-call
  - any([x.id for x in bar])
2 + any(x.id for x in bar)
3 | # snapshot: unnecessary-comprehension-in-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C419]: Unnecessary list comprehension
 --> src/mdtest_snippet.py:4:5
  |
4 | all([x.id for x in bar])
  |     ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
3 | # snapshot: unnecessary-comprehension-in-call
  - all([x.id for x in bar])
4 + all(x.id for x in bar)
5 | # snapshot: unnecessary-comprehension-in-call
  |
note: This is an unsafe fix and may change runtime behavior
```

The same replacement applies to a set comprehension when duplicate values cannot affect the result.

```py
# snapshot: unnecessary-comprehension-in-call
any({x.id for x in bar})
```

```snapshot
error[C419]: Unnecessary set comprehension
 --> src/mdtest_snippet.py:6:5
  |
6 | any({x.id for x in bar})
  |     ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
5 | # snapshot: unnecessary-comprehension-in-call
  - any({x.id for x in bar})
6 + any(x.id for x in bar)
7 | # snapshot: unnecessary-comprehension-in-call
  |
note: This is an unsafe fix and may change runtime behavior
```

`all` is also invariant under duplicate inputs.

```py
# snapshot: unnecessary-comprehension-in-call
all({x.id for x in bar})

```

```snapshot
error[C419]: Unnecessary set comprehension
 --> src/mdtest_snippet.py:8:5
  |
8 | all({x.id for x in bar})
  |     ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
7 | # snapshot: unnecessary-comprehension-in-call
  - all({x.id for x in bar})
8 + all(x.id for x in bar)
  |
note: This is an unsafe fix and may change runtime behavior
```

## Additional calls in preview

```toml
target-version = "py315"
lint.select = ["C419"]
lint.preview = true
```

In preview, list comprehensions passed to `sum`, `min`, and `max` are checked too, including `sum`
with a start value.

```py
# snapshot: unnecessary-comprehension-in-call
sum([x.val for x in bar])
# snapshot: unnecessary-comprehension-in-call
min([x.val for x in bar])
# snapshot: unnecessary-comprehension-in-call
max([x.val for x in bar])
# snapshot: unnecessary-comprehension-in-call
sum([x.val for x in bar], 0)
```

```snapshot
error[C419]: Unnecessary list comprehension
 --> src/mdtest_snippet.py:2:5
  |
2 | sum([x.val for x in bar])
  |     ^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
1 | # snapshot: unnecessary-comprehension-in-call
  - sum([x.val for x in bar])
2 + sum(x.val for x in bar)
3 | # snapshot: unnecessary-comprehension-in-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C419]: Unnecessary list comprehension
 --> src/mdtest_snippet.py:4:5
  |
4 | min([x.val for x in bar])
  |     ^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
3 | # snapshot: unnecessary-comprehension-in-call
  - min([x.val for x in bar])
4 + min(x.val for x in bar)
5 | # snapshot: unnecessary-comprehension-in-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C419]: Unnecessary list comprehension
 --> src/mdtest_snippet.py:6:5
  |
6 | max([x.val for x in bar])
  |     ^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
5 | # snapshot: unnecessary-comprehension-in-call
  - max([x.val for x in bar])
6 + max(x.val for x in bar)
7 | # snapshot: unnecessary-comprehension-in-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C419]: Unnecessary list comprehension
 --> src/mdtest_snippet.py:8:5
  |
8 | sum([x.val for x in bar], 0)
  |     ^^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
7 | # snapshot: unnecessary-comprehension-in-call
  - sum([x.val for x in bar], 0)
8 + sum((x.val for x in bar), 0)
9 | sum(x.val for x in bar)
  |
note: This is an unsafe fix and may change runtime behavior
```

Existing generator expressions are accepted.

```py
sum(x.val for x in bar)
min(x.val for x in bar)
max(x.val for x in bar)
sum((x.val for x in bar), 0)

```

## Unpacking comprehensions

Python 3.15 unpacking list and set comprehensions are recognized.

```py
xs = [[1], [2]]

# snapshot: unnecessary-comprehension-in-call
all([*x for x in xs])
# snapshot: unnecessary-comprehension-in-call
any({*x for x in xs})

```

```snapshot
error[C419]: Unnecessary list comprehension
 --> src/mdtest_snippet.py:4:5
  |
4 | all([*x for x in xs])
  |     ^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
3 | # snapshot: unnecessary-comprehension-in-call
  - all([*x for x in xs])
4 + all(*x for x in xs)
5 | # snapshot: unnecessary-comprehension-in-call
  |
note: This is an unsafe fix and may change runtime behavior


error[C419]: Unnecessary set comprehension
 --> src/mdtest_snippet.py:6:5
  |
6 | any({*x for x in xs})
  |     ^^^^^^^^^^^^^^^^
help: Remove unnecessary comprehension
  |
5 | # snapshot: unnecessary-comprehension-in-call
  - any({*x for x in xs})
6 + any(*x for x in xs)
  |
note: This is an unsafe fix and may change runtime behavior
```

## Shadowed builtins

A shadowed `all` does not refer to the builtin and is accepted.

```py
# no lint if shadowed
def all(x): pass
all([x.id for x in bar])

```
