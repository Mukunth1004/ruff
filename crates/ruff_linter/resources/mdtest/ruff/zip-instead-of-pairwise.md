# `zip-instead-of-pairwise` (`RUF007`)

```toml
target-version = "py315"
lint.select = ["RUF007"]
```

## Adjacent pairs

<!-- fmt:off -->

Different inputs, non-consecutive slices, and calls with more than two iterables are accepted.

```py
input = [1, 2, 3]
otherInput = [2, 3, 4]
foo = [1, 2, 3, 4]

zip(input, otherInput)  # different inputs
zip(input, otherInput[1:])  # different inputs
zip(input, input[2:])  # not successive
zip(input[:-1], input[2:])  # not successive
list(zip(input, otherInput))  # nested call
zip(input, input[1::2])  # not successive
zip(foo[:-1], foo[1:], foo, strict=False)  # more than 2 inputs
zip(foo[:-1], foo[1:], foo, strict=True)  # more than 2 inputs
```

A zip of consecutive slices can use `itertools.pairwise`; the unsafe fix adapts the slice bounds.

```py

# snapshot: zip-instead-of-pairwise
zip(input, input[1:])
# snapshot: zip-instead-of-pairwise
zip(input, input[1::1])
# snapshot: zip-instead-of-pairwise
zip(input[:-1], input[1:])
# snapshot: zip-instead-of-pairwise
zip(input[1:], input[2:])
# snapshot: zip-instead-of-pairwise
zip(input[1:-1], input[2:])
```

```snapshot
error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:15:1
   |
15 | zip(input, input[1:])
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
15 | # snapshot: zip-instead-of-pairwise
   - zip(input, input[1:])
16 + itertools.pairwise(input)
17 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:17:1
   |
17 | zip(input, input[1::1])
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
17 | # snapshot: zip-instead-of-pairwise
   - zip(input, input[1::1])
18 + itertools.pairwise(input)
19 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:19:1
   |
19 | zip(input[:-1], input[1:])
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
19 | # snapshot: zip-instead-of-pairwise
   - zip(input[:-1], input[1:])
20 + itertools.pairwise(input)
21 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:21:1
   |
21 | zip(input[1:], input[2:])
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
21 | # snapshot: zip-instead-of-pairwise
   - zip(input[1:], input[2:])
22 + itertools.pairwise(input)
23 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:23:1
   |
23 | zip(input[1:-1], input[2:])
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
23 | # snapshot: zip-instead-of-pairwise
   - zip(input[1:-1], input[2:])
24 + itertools.pairwise(input)
25 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior
```

The replacement also applies inside an enclosing call.

```py
# snapshot: zip-instead-of-pairwise
list(zip(input, input[1:]))
# snapshot: zip-instead-of-pairwise
list(zip(input[:-1], input[1:]))
```

```snapshot
error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:25:6
   |
25 | list(zip(input, input[1:]))
   |      ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
25 | # snapshot: zip-instead-of-pairwise
   - list(zip(input, input[1:]))
26 + list(itertools.pairwise(input))
27 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:27:6
   |
27 | list(zip(input[:-1], input[1:]))
   |      ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
27 | # snapshot: zip-instead-of-pairwise
   - list(zip(input[:-1], input[1:]))
28 + list(itertools.pairwise(input))
29 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior
```

An explicit `strict` argument is handled as part of the unsafe replacement.

```py
# snapshot: zip-instead-of-pairwise
zip(foo[:-1], foo[1:], strict=True)
# snapshot: zip-instead-of-pairwise
zip(foo[:-1], foo[1:], strict=False)
# snapshot: zip-instead-of-pairwise
zip(foo[:-1], foo[1:], strict=bool(foo))

```

```snapshot
error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:29:1
   |
29 | zip(foo[:-1], foo[1:], strict=True)
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
29 | # snapshot: zip-instead-of-pairwise
   - zip(foo[:-1], foo[1:], strict=True)
30 + itertools.pairwise(foo)
31 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:31:1
   |
31 | zip(foo[:-1], foo[1:], strict=False)
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
31 | # snapshot: zip-instead-of-pairwise
   - zip(foo[:-1], foo[1:], strict=False)
32 + itertools.pairwise(foo)
33 | # snapshot: zip-instead-of-pairwise
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF007]: Prefer `itertools.pairwise()` over `zip()` when iterating over successive pairs
  --> src/mdtest_snippet.py:33:1
   |
33 | zip(foo[:-1], foo[1:], strict=bool(foo))
   | ^^^
help: Replace `zip()` with `itertools.pairwise()`
   |
1  + import itertools
2  | input = [1, 2, 3]
--------------------------------------------------------------------------------
33 | # snapshot: zip-instead-of-pairwise
   - zip(foo[:-1], foo[1:], strict=bool(foo))
34 + itertools.pairwise(foo)
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
