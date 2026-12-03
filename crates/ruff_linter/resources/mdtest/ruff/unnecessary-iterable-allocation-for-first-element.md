# `unnecessary-iterable-allocation-for-first-element` (`RUF015`)

```toml
target-version = "py315"
lint.select = ["RUF015"]
```

## Extracting the first element

<!-- fmt:off -->

Materializing an iterable only to index its first element is reported. Ruff offers an unsafe
`next` replacement.

```py
x = range(10)

# snapshot: unnecessary-iterable-allocation-for-first-element
list(x)[0]
```

```snapshot
error[RUF015]: Prefer `next(iter(x))` over single element slice
 --> src/mdtest_snippet.py:4:1
  |
4 | list(x)[0]
  | ^^^^^^^^^^
help: Replace with `next(iter(x))`
  |
3 | # snapshot: unnecessary-iterable-allocation-for-first-element
  - list(x)[0]
4 + next(iter(x))
5 | # snapshot: unnecessary-iterable-allocation-for-first-element
  |
note: This is an unsafe fix and may change runtime behavior
```

The same operation on a tuple, generator expression, or list comprehension is checked.

```py
# snapshot: unnecessary-iterable-allocation-for-first-element
tuple(x)[0]
# snapshot: unnecessary-iterable-allocation-for-first-element
list(i for i in x)[0]
# snapshot: unnecessary-iterable-allocation-for-first-element
[i for i in x][0]
```

```snapshot
error[RUF015]: Prefer `next(iter(x))` over single element slice
 --> src/mdtest_snippet.py:6:1
  |
6 | tuple(x)[0]
  | ^^^^^^^^^^^
help: Replace with `next(iter(x))`
  |
5 | # snapshot: unnecessary-iterable-allocation-for-first-element
  - tuple(x)[0]
6 + next(iter(x))
7 | # snapshot: unnecessary-iterable-allocation-for-first-element
  |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x))` over single element slice
 --> src/mdtest_snippet.py:8:1
  |
8 | list(i for i in x)[0]
  | ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next(iter(x))`
  |
7 | # snapshot: unnecessary-iterable-allocation-for-first-element
  - list(i for i in x)[0]
8 + next(iter(x))
9 | # snapshot: unnecessary-iterable-allocation-for-first-element
  |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x))` over single element slice
  --> src/mdtest_snippet.py:10:1
   |
10 | [i for i in x][0]
   | ^^^^^^^^^^^^^^^^^
help: Replace with `next(iter(x))`
   |
9  | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [i for i in x][0]
10 + next(iter(x))
11 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Other indexes, slices, and allocations without first-element extraction are accepted.

```py

list(x)
list(x)[1]
list(x)[-1]
list(x)[1:]
list(x)[:3:2]
list(x)[::2]
list(x)[::]
[i for i in x]
[i for i in x][1]
[i for i in x][-1]
[i for i in x][:1]
[i for i in x][:1:1]
[i for i in x][:1:2]
[i for i in x][1:]
[i for i in x][:3:2]
[i for i in x][::2]
[i for i in x][::]
```

Comprehensions that transform or filter elements become generator expressions.

```py

# snapshot: unnecessary-iterable-allocation-for-first-element
[i + 1 for i in x][0]
# snapshot: unnecessary-iterable-allocation-for-first-element
[i for i in x if i > 5][0]
# snapshot: unnecessary-iterable-allocation-for-first-element
[(i, i + 1) for i in x][0]
```

```snapshot
error[RUF015]: Prefer `next(i + 1 for i in x)` over single element slice
  --> src/mdtest_snippet.py:31:1
   |
31 | [i + 1 for i in x][0]
   | ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next(i + 1 for i in x)`
   |
30 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [i + 1 for i in x][0]
31 + next(i + 1 for i in x)
32 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(i for i in x if i > 5)` over single element slice
  --> src/mdtest_snippet.py:33:1
   |
33 | [i for i in x if i > 5][0]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next(i for i in x if i > 5)`
   |
32 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [i for i in x if i > 5][0]
33 + next(i for i in x if i > 5)
34 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next((i, i + 1) for i in x)` over single element slice
  --> src/mdtest_snippet.py:35:1
   |
35 | [(i, i + 1) for i in x][0]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next((i, i + 1) for i in x)`
   |
34 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [(i, i + 1) for i in x][0]
35 + next((i, i + 1) for i in x)
36 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Multiple generators are preserved.

```py

y = range(10)
# snapshot: unnecessary-iterable-allocation-for-first-element
[i + j for i in x for j in y][0]
```

```snapshot
error[RUF015]: Prefer `next(i + j for i in x for j in y)` over single element slice
  --> src/mdtest_snippet.py:39:1
   |
39 | [i + j for i in x for j in y][0]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next(i + j for i in x for j in y)`
   |
38 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [i + j for i in x for j in y][0]
39 + next(i + j for i in x for j in y)
40 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Calls, attributes, and subscript operands are wrapped in `iter`.

```py

# snapshot: unnecessary-iterable-allocation-for-first-element
list(range(10))[0]
# snapshot: unnecessary-iterable-allocation-for-first-element
list(x.y)[0]
# snapshot: unnecessary-iterable-allocation-for-first-element
list(x["y"])[0]
```

```snapshot
error[RUF015]: Prefer `next(iter(range(10)))` over single element slice
  --> src/mdtest_snippet.py:42:1
   |
42 | list(range(10))[0]
   | ^^^^^^^^^^^^^^^^^^
help: Replace with `next(iter(range(10)))`
   |
41 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - list(range(10))[0]
42 + next(iter(range(10)))
43 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x.y))` over single element slice
  --> src/mdtest_snippet.py:44:1
   |
44 | list(x.y)[0]
   | ^^^^^^^^^^^^
help: Replace with `next(iter(x.y))`
   |
43 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - list(x.y)[0]
44 + next(iter(x.y))
45 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x["y"]))` over single element slice
  --> src/mdtest_snippet.py:46:1
   |
46 | list(x["y"])[0]
   | ^^^^^^^^^^^^^^^
help: Replace with `next(iter(x["y"]))`
   |
45 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - list(x["y"])[0]
46 + next(iter(x["y"]))
47 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior
```

A list containing a single starred iterable is recognized too.

```py
# snapshot: unnecessary-iterable-allocation-for-first-element
[*range(10)][0]
# snapshot: unnecessary-iterable-allocation-for-first-element
[*x["y"]][0]
# error: 1 [unnecessary-iterable-allocation-for-first-element] "Prefer `next(iter(x.y))` over single element slice"
[*x.y][0]
# snapshot: unnecessary-iterable-allocation-for-first-element
[* x.y][0]
```

```snapshot
error[RUF015]: Prefer `next(iter(range(10)))` over single element slice
  --> src/mdtest_snippet.py:48:1
   |
48 | [*range(10)][0]
   | ^^^^^^^^^^^^^^^
help: Replace with `next(iter(range(10)))`
   |
47 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [*range(10)][0]
48 + next(iter(range(10)))
49 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x["y"]))` over single element slice
  --> src/mdtest_snippet.py:50:1
   |
50 | [*x["y"]][0]
   | ^^^^^^^^^^^^
help: Replace with `next(iter(x["y"]))`
   |
49 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [*x["y"]][0]
50 + next(iter(x["y"]))
51 | # error: 1 [unnecessary-iterable-allocation-for-first-element] "Prefer `next(iter(x.y))` over single element slice"
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x.y))` over single element slice
  --> src/mdtest_snippet.py:54:1
   |
54 | [* x.y][0]
   | ^^^^^^^^^^
help: Replace with `next(iter(x.y))`
   |
53 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [* x.y][0]
54 + next(iter(x.y))
55 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior
```

The list may span multiple lines.

```py
# snapshot: unnecessary-iterable-allocation-for-first-element
[
    *x.y
][0]
```

```snapshot
error[RUF015]: Prefer `next(iter(x.y))` over single element slice
  --> src/mdtest_snippet.py:56:1
   |
56 | / [
57 | |     *x.y
58 | | ][0]
   | |____^
help: Replace with `next(iter(x.y))`
   |
55 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [
   -     *x.y
   - ][0]
56 + next(iter(x.y))
57 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A multiline comprehension is rewritten as a generator expression.

```py

# snapshot: unnecessary-iterable-allocation-for-first-element
revision_heads_map_ast = [
    a
    for a in revision_heads_map_ast_obj.body
    if isinstance(a, ast.Assign) and a.targets[0].id == "REVISION_HEADS_MAP"
][0]
```

```snapshot
error[RUF015]: Prefer `next(...)` over single element slice
  --> src/mdtest_snippet.py:61:26
   |
61 |   revision_heads_map_ast = [
   |  __________________________^
62 | |     a
63 | |     for a in revision_heads_map_ast_obj.body
64 | |     if isinstance(a, ast.Assign) and a.targets[0].id == "REVISION_HEADS_MAP"
65 | | ][0]
   | |____^
help: Replace with `next(...)`
   |
60 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - revision_heads_map_ast = [
61 + revision_heads_map_ast = next(
62 |     a
63 |     for a in revision_heads_map_ast_obj.body
64 |     if isinstance(a, ast.Assign) and a.targets[0].id == "REVISION_HEADS_MAP"
   - ][0]
65 + )
66 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A known `zip` iterator can be passed directly to `next`.

```py

# snapshot: unnecessary-iterable-allocation-for-first-element
list(zip(x, y))[0]
# snapshot: unnecessary-iterable-allocation-for-first-element
[*zip(x, y)][0]
```

```snapshot
error[RUF015]: Prefer `next(zip(x, y))` over single element slice
  --> src/mdtest_snippet.py:68:1
   |
68 | list(zip(x, y))[0]
   | ^^^^^^^^^^^^^^^^^^
help: Replace with `next(zip(x, y))`
   |
67 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - list(zip(x, y))[0]
68 + next(zip(x, y))
69 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(zip(x, y))` over single element slice
  --> src/mdtest_snippet.py:70:1
   |
70 | [*zip(x, y)][0]
   | ^^^^^^^^^^^^^^^
help: Replace with `next(zip(x, y))`
   |
69 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [*zip(x, y)][0]
70 + next(zip(x, y))
71 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Calling `pop(0)` on a newly allocated collection is checked in the same way.

```py

# snapshot: unnecessary-iterable-allocation-for-first-element
list(x).pop(0)
# snapshot: unnecessary-iterable-allocation-for-first-element
[i for i in x].pop(0)
# snapshot: unnecessary-iterable-allocation-for-first-element
list(i for i in x).pop(0)
```

```snapshot
error[RUF015]: Prefer `next(iter(x))` over single element slice
  --> src/mdtest_snippet.py:73:1
   |
73 | list(x).pop(0)
   | ^^^^^^^^^^^^^^
help: Replace with `next(iter(x))`
   |
72 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - list(x).pop(0)
73 + next(iter(x))
74 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x))` over single element slice
  --> src/mdtest_snippet.py:75:1
   |
75 | [i for i in x].pop(0)
   | ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next(iter(x))`
   |
74 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - [i for i in x].pop(0)
75 + next(iter(x))
76 | # snapshot: unnecessary-iterable-allocation-for-first-element
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF015]: Prefer `next(iter(x))` over single element slice
  --> src/mdtest_snippet.py:77:1
   |
77 | list(i for i in x).pop(0)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next(iter(x))`
   |
76 | # snapshot: unnecessary-iterable-allocation-for-first-element
   - list(i for i in x).pop(0)
77 + next(iter(x))
78 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Other methods or indexes are accepted. A shadowed `zip` is treated as an arbitrary iterable.

```py

list(x).pop(1)
list(x).remove(0)
list(x).remove(1)


def test():
    zip = list  # Overwrite the builtin zip
    # snapshot: unnecessary-iterable-allocation-for-first-element
    list(zip(x, y))[0]

```

```snapshot
error[RUF015]: Prefer `next(iter(zip(x, y)))` over single element slice
  --> src/mdtest_snippet.py:87:5
   |
87 |     list(zip(x, y))[0]
   |     ^^^^^^^^^^^^^^^^^^
help: Replace with `next(iter(zip(x, y)))`
   |
86 |     # snapshot: unnecessary-iterable-allocation-for-first-element
   -     list(zip(x, y))[0]
87 +     next(iter(zip(x, y)))
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Python 3.15 unpacking comprehensions

<!-- fmt:off -->

Python 3.15 unpacking comprehensions can be passed directly to `next`.

```py
xs = [[1], [2]]

# snapshot: unnecessary-iterable-allocation-for-first-element
[*x for x in xs][0]
```

```snapshot
error[RUF015]: Prefer `next(*x for x in xs)` over single element slice
 --> src/mdtest_snippet.py:4:1
  |
4 | [*x for x in xs][0]
  | ^^^^^^^^^^^^^^^^^^^
help: Replace with `next(*x for x in xs)`
  |
3 | # snapshot: unnecessary-iterable-allocation-for-first-element
  - [*x for x in xs][0]
4 + next(*x for x in xs)
5 | # snapshot: unnecessary-iterable-allocation-for-first-element
  |
note: This is an unsafe fix and may change runtime behavior
```

An unpacking generator inside `list` is handled as well.

```py
# snapshot: unnecessary-iterable-allocation-for-first-element
list(*x for x in xs)[0]

```

```snapshot
error[RUF015]: Prefer `next(*x for x in xs)` over single element slice
 --> src/mdtest_snippet.py:6:1
  |
6 | list(*x for x in xs)[0]
  | ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `next(*x for x in xs)`
  |
5 | # snapshot: unnecessary-iterable-allocation-for-first-element
  - list(*x for x in xs)[0]
6 + next(*x for x in xs)
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
