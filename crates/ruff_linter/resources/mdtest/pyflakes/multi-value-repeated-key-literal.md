# `multi-value-repeated-key-literal` (`F601`)

```toml
target-version = "py315"
lint.select = ["F601"]
```

## Repeated literal keys

<!-- fmt:off -->

Ruff reports repeated string, tuple, numeric, and bytes keys. Numeric keys can also collide when
their types differ.

```py
x = {
    "a": 1,
    # snapshot: multi-value-repeated-key-literal
    "a": 2,
    "b": 3,
    ("a", "b"): 3,
    # snapshot: multi-value-repeated-key-literal
    ("a", "b"): 4,
    1.0: 2,
    # snapshot: multi-value-repeated-key-literal
    1: 0,
    # error: 5 [multi-value-repeated-key-literal] "Dictionary key literal `1` repeated (`1` hashes to the same value as `1.0`)"
    1: 3,
    b"123": 1,
    # snapshot: multi-value-repeated-key-literal
    b"123": 4,
}

```

```snapshot
error[F601]: Dictionary key literal `"a"` repeated
 --> src/mdtest_snippet.py:4:5
  |
4 |     "a": 2,
  |     ^^^
help: Remove repeated key literal `"a"`


error[F601]: Dictionary key literal `("a", "b")` repeated
 --> src/mdtest_snippet.py:8:5
  |
8 |     ("a", "b"): 4,
  |     ^^^^^^^^^^
help: Remove repeated key literal `("a", "b")`


error[F601]: Dictionary key literal `1` repeated (`1` hashes to the same value as `1.0`)
  --> src/mdtest_snippet.py:11:5
   |
11 |     1: 0,
   |     ^
help: Remove repeated key literal `1`


error[F601]: Dictionary key literal `b"123"` repeated
  --> src/mdtest_snippet.py:16:5
   |
16 |     b"123": 4,
   |     ^^^^^^
help: Remove repeated key literal `b"123"`
```

A duplicate with the same value can also be removed from a one-line dictionary; intervening entries
are retained. Tuple keys are compared as literals.

```py
# snapshot: multi-value-repeated-key-literal
x = {"a": 1, "a": 1}
# snapshot: multi-value-repeated-key-literal
x = {"a": 1, "b": 2, "a": 1}

x = {
    ('a', 'b'): 'asdf',
    # snapshot: multi-value-repeated-key-literal
    ('a', 'b'): 'qwer',
}

```

```snapshot
error[F601]: Dictionary key literal `"a"` repeated
  --> src/mdtest_snippet.py:20:14
   |
20 | x = {"a": 1, "a": 1}
   |              ^^^
help: Remove repeated key literal `"a"`
   |
19 | # snapshot: multi-value-repeated-key-literal
   - x = {"a": 1, "a": 1}
20 + x = {"a": 1}
21 | # snapshot: multi-value-repeated-key-literal
   |
note: This is an unsafe fix and may change runtime behavior


error[F601]: Dictionary key literal `"a"` repeated
  --> src/mdtest_snippet.py:22:22
   |
22 | x = {"a": 1, "b": 2, "a": 1}
   |                      ^^^
help: Remove repeated key literal `"a"`
   |
21 | # snapshot: multi-value-repeated-key-literal
   - x = {"a": 1, "b": 2, "a": 1}
22 + x = {"a": 1, "b": 2}
23 |
   |
note: This is an unsafe fix and may change runtime behavior


error[F601]: Dictionary key literal `('a', 'b')` repeated
  --> src/mdtest_snippet.py:27:5
   |
27 |     ('a', 'b'): 'qwer',
   |     ^^^^^^^^^^
help: Remove repeated key literal `('a', 'b')`
```

For [#4897](https://github.com/astral-sh/ruff/issues/4897), redundant parentheses around either
value do not prevent the duplicate-key fix.

```py
# snapshot: multi-value-repeated-key-literal
t={"x":"test123", "x":("test123")}

# snapshot: multi-value-repeated-key-literal
t={"x":("test123"), "x":"test123"}

```

```snapshot
error[F601]: Dictionary key literal `"x"` repeated
  --> src/mdtest_snippet.py:31:19
   |
31 | t={"x":"test123", "x":("test123")}
   |                   ^^^
help: Remove repeated key literal `"x"`
   |
30 | # snapshot: multi-value-repeated-key-literal
   - t={"x":"test123", "x":("test123")}
31 + t={"x":"test123"}
32 |
   |
note: This is an unsafe fix and may change runtime behavior


error[F601]: Dictionary key literal `"x"` repeated
  --> src/mdtest_snippet.py:34:21
   |
34 | t={"x":("test123"), "x":"test123"}
   |                     ^^^
help: Remove repeated key literal `"x"`
   |
33 | # snapshot: multi-value-repeated-key-literal
   - t={"x":("test123"), "x":"test123"}
34 + t={"x":("test123")}
35 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Booleans, integers, floats, and complex-number literals can compare as equivalent dictionary keys.
Calls and a sufficiently large integer paired with a rounded complex literal are accepted.

```py
x = {
    1: "abc",
    # snapshot: multi-value-repeated-key-literal
    1: "def",
    # snapshot: multi-value-repeated-key-literal
    True: "ghi",
    0: "foo",
    # snapshot: multi-value-repeated-key-literal
    0: "bar",
    # snapshot: multi-value-repeated-key-literal
    False: "baz",
}

x = {(f(), 2): 1, (f(), 2.0): 2}
x = {9007199254740993: 1, 9007199254740993 + 0j: 2}

```

```snapshot
error[F601]: Dictionary key literal `1` repeated
  --> src/mdtest_snippet.py:39:5
   |
39 |     1: "def",
   |     ^
help: Remove repeated key literal `1`


error[F601]: Dictionary key literal `True` repeated (`True` hashes to the same value as `1`)
  --> src/mdtest_snippet.py:41:5
   |
41 |     True: "ghi",
   |     ^^^^
help: Remove repeated key literal `True`


error[F601]: Dictionary key literal `0` repeated
  --> src/mdtest_snippet.py:44:5
   |
44 |     0: "bar",
   |     ^
help: Remove repeated key literal `0`


error[F601]: Dictionary key literal `False` repeated (`False` hashes to the same value as `0`)
  --> src/mdtest_snippet.py:46:5
   |
46 |     False: "baz",
   |     ^^^^^
help: Remove repeated key literal `False`
```

Regression for <https://github.com/astral-sh/ruff/pull/25982#pullrequestreview-4495269928>: signed
zero and complex literals retain their Python equality and hashing relationships.

```py
# snapshot: multi-value-repeated-key-literal
x = {False: 1, -0: 2}
# snapshot: multi-value-repeated-key-literal
x = {-0: 1, False: 2}
# snapshot: multi-value-repeated-key-literal
x = {True: 1, 1 + 0j: 2}
# snapshot: multi-value-repeated-key-literal
x = {1 + 0j: 1, True: 2}
# snapshot: multi-value-repeated-key-literal
x = {-1: 1, -1 + 0j: 2}
# snapshot: multi-value-repeated-key-literal
x = {-1 + 0j: 1, -1: 2}
# snapshot: multi-value-repeated-key-literal
x = {-1 + 2j: 1, -1 + 2j: 2}

```

```snapshot
error[F601]: Dictionary key literal `-0` repeated (`-0` hashes to the same value as `False`)
  --> src/mdtest_snippet.py:53:16
   |
53 | x = {False: 1, -0: 2}
   |                ^^
help: Remove repeated key literal `-0`


error[F601]: Dictionary key literal `False` repeated (`False` hashes to the same value as `-0`)
  --> src/mdtest_snippet.py:55:13
   |
55 | x = {-0: 1, False: 2}
   |             ^^^^^
help: Remove repeated key literal `False`


error[F601]: Dictionary key literal `1 + 0j` repeated (`1 + 0j` hashes to the same value as `True`)
  --> src/mdtest_snippet.py:57:15
   |
57 | x = {True: 1, 1 + 0j: 2}
   |               ^^^^^^
help: Remove repeated key literal `1 + 0j`


error[F601]: Dictionary key literal `True` repeated (`True` hashes to the same value as `1 + 0j`)
  --> src/mdtest_snippet.py:59:17
   |
59 | x = {1 + 0j: 1, True: 2}
   |                 ^^^^
help: Remove repeated key literal `True`


error[F601]: Dictionary key literal `-1 + 0j` repeated (`-1 + 0j` hashes to the same value as `-1`)
  --> src/mdtest_snippet.py:61:13
   |
61 | x = {-1: 1, -1 + 0j: 2}
   |             ^^^^^^^
help: Remove repeated key literal `-1 + 0j`


error[F601]: Dictionary key literal `-1` repeated (`-1` hashes to the same value as `-1 + 0j`)
  --> src/mdtest_snippet.py:63:18
   |
63 | x = {-1 + 0j: 1, -1: 2}
   |                  ^^
help: Remove repeated key literal `-1`


error[F601]: Dictionary key literal `-1 + 2j` repeated
  --> src/mdtest_snippet.py:65:18
   |
65 | x = {-1 + 2j: 1, -1 + 2j: 2}
   |                  ^^^^^^^
help: Remove repeated key literal `-1 + 2j`
```

<!-- fmt:on -->
