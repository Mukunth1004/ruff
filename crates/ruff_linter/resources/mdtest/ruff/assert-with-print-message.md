# `assert-with-print-message` (`RUF030`)

```toml
target-version = "py315"
lint.select = ["RUF030"]
```

## Printed assertion messages

<!-- fmt:off -->

Using `print` as an assertion message is reported: it returns `None`. Ruff offers an unsafe
replacement with the printed text, joining implicitly concatenated literals.

```py
U00A0 = "\u00a0"

# snapshot: assert-with-print-message
assert True, print("This print is not intentional.")

# snapshot: assert-with-print-message
assert True, print("This print" " is not intentional.")
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
 --> src/mdtest_snippet.py:4:14
  |
4 | assert True, print("This print is not intentional.")
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
  |
3 | # snapshot: assert-with-print-message
  - assert True, print("This print is not intentional.")
4 + assert True, "This print is not intentional."
5 |
  |
note: This is an unsafe fix and may change runtime behavior


error[RUF030]: `print()` call in `assert` statement is likely unintentional
 --> src/mdtest_snippet.py:7:14
  |
7 | assert True, print("This print" " is not intentional.")
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
  |
6 | # snapshot: assert-with-print-message
  - assert True, print("This print" " is not intentional.")
7 + assert True, "This print is not intentional."
8 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Separate positional strings are joined with spaces, including when an argument itself contains
adjacent literals.

```py

# snapshot: assert-with-print-message
assert True, print("This print", "is not intentional")

# snapshot: assert-with-print-message
assert True, print("This " "print", "is not intentional.")
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:10:14
   |
10 | assert True, print("This print", "is not intentional")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
9  | # snapshot: assert-with-print-message
   - assert True, print("This print", "is not intentional")
10 + assert True, "This print is not intentional"
11 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:13:14
   |
13 | assert True, print("This " "print", "is not intentional.")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
12 | # snapshot: assert-with-print-message
   - assert True, print("This " "print", "is not intentional.")
13 + assert True, "This print is not intentional."
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A nonliteral argument becomes an interpolation in an f-string. Different quote styles are combined
into one string.

```py

# snapshot: assert-with-print-message
assert True, print("This", print.__name__, "is not intentional.")

# snapshot: assert-with-print-message
assert True, print("This print", 'is not intentional', """and should be removed""")
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:16:14
   |
16 | assert True, print("This", print.__name__, "is not intentional.")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
15 | # snapshot: assert-with-print-message
   - assert True, print("This", print.__name__, "is not intentional.")
16 + assert True, f"This {print.__name__} is not intentional."
17 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:19:14
   |
19 | assert True, print("This print", 'is not intentional', """and should be removed""")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
18 | # snapshot: assert-with-print-message
   - assert True, print("This print", 'is not intentional', """and should be removed""")
19 + assert True, "This print is not intentional and should be removed"
20 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A literal separator is preserved, and `sep=None` uses the default space.

```py

# snapshot: assert-with-print-message
assert True, print("This print", "is not intentional", sep="|")

# snapshot: assert-with-print-message
assert True, print("This print", "is not intentional", sep=None)
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:22:14
   |
22 | assert True, print("This print", "is not intentional", sep="|")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
21 | # snapshot: assert-with-print-message
   - assert True, print("This print", "is not intentional", sep="|")
22 + assert True, "This print|is not intentional"
23 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:25:14
   |
25 | assert True, print("This print", "is not intentional", sep=None)
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
24 | # snapshot: assert-with-print-message
   - assert True, print("This print", "is not intentional", sep=None)
25 + assert True, "This print is not intentional"
26 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A variable separator is interpolated into an f-string.

```py

# snapshot: assert-with-print-message
assert True, print("This print", "is not intentional", sep=U00A0)
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:28:14
   |
28 | assert True, print("This print", "is not intentional", sep=U00A0)
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
27 | # snapshot: assert-with-print-message
   - assert True, print("This print", "is not intentional", sep=U00A0)
28 + assert True, f"This print{U00A0}is not intentional"
29 |
   |
note: This is an unsafe fix and may change runtime behavior
```

An f-string with no replacements simplifies to a string literal.

```py

# snapshot: assert-with-print-message
assert True, print(f"This f-string is just a literal.")
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:31:14
   |
31 | assert True, print(f"This f-string is just a literal.")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
30 | # snapshot: assert-with-print-message
   - assert True, print(f"This f-string is just a literal.")
31 + assert True, "This f-string is just a literal."
32 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Existing f-string replacements are preserved when joined with other arguments or a literal
separator.

```py

# snapshot: assert-with-print-message
assert True, print("This print", f"is not {'intentional':s}")

# snapshot: assert-with-print-message
assert True, print("This print", f"is not {'intentional':s}", sep="|")
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:34:14
   |
34 | assert True, print("This print", f"is not {'intentional':s}")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
33 | # snapshot: assert-with-print-message
   - assert True, print("This print", f"is not {'intentional':s}")
34 + assert True, f"This print is not {'intentional':s}"
35 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:37:14
   |
37 | assert True, print("This print", f"is not {'intentional':s}", sep="|")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
36 | # snapshot: assert-with-print-message
   - assert True, print("This print", f"is not {'intentional':s}", sep="|")
37 + assert True, f"This print|is not {'intentional':s}"
38 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A single f-string is kept, and an otherwise unused separator does not change its output.

```py

# snapshot: assert-with-print-message
assert True, print(f"This print is not {'intentional':s}")

# snapshot: assert-with-print-message
assert True, print(f"This print is not {'intentional':s}", sep="|")
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:40:14
   |
40 | assert True, print(f"This print is not {'intentional':s}")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
39 | # snapshot: assert-with-print-message
   - assert True, print(f"This print is not {'intentional':s}")
40 + assert True, f"This print is not {'intentional':s}"
41 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:43:14
   |
43 | assert True, print(f"This print is not {'intentional':s}", sep="|")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
42 | # snapshot: assert-with-print-message
   - assert True, print(f"This print is not {'intentional':s}", sep="|")
43 + assert True, f"This print is not {'intentional':s}"
44 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Multiple nonliteral arguments and a variable separator all remain interpolated.

```py

condition = "True is True"
maintainer = "John Doe"
# snapshot: assert-with-print-message
assert True, print("Unreachable due to", condition, f", ask {maintainer} for advice", sep=U00A0)
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:48:14
   |
48 | assert True, print("Unreachable due to", condition, f", ask {maintainer} for advice", sep=U00A0)
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
47 | # snapshot: assert-with-print-message
   - assert True, print("Unreachable due to", condition, f", ask {maintainer} for advice", sep=U00A0)
48 + assert True, f"Unreachable due to{U00A0}{condition}{U00A0}, ask {maintainer} for advice"
49 |
   |
note: This is an unsafe fix and may change runtime behavior
```

With no printed arguments, the unsafe fix removes the assertion message, whether or not a
separator is supplied.

```py

# snapshot: assert-with-print-message
assert True, print()

# snapshot: assert-with-print-message
assert True, print(sep=" ")
```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:51:14
   |
51 | assert True, print()
   |              ^^^^^^^
help: Remove `print`
   |
50 | # snapshot: assert-with-print-message
   - assert True, print()
51 + assert True
52 |
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:54:14
   |
54 | assert True, print(sep=" ")
   |              ^^^^^^^^^^^^^^
help: Remove `print`
   |
53 | # snapshot: assert-with-print-message
   - assert True, print(sep=" ")
54 + assert True
55 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A shadowed `print` function is accepted.

```py

def print(s: str):
    return "This is my assertion error message: " + s

assert True, print("this print shall not be removed.")
```

An explicit `builtins.print` call is still recognized after the unqualified name is shadowed.

```py

import builtins

# snapshot: assert-with-print-message
assert True, builtins.print("This print should be removed.")

```

```snapshot
error[RUF030]: `print()` call in `assert` statement is likely unintentional
  --> src/mdtest_snippet.py:64:14
   |
64 | assert True, builtins.print("This print should be removed.")
   |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `print`
   |
63 | # snapshot: assert-with-print-message
   - assert True, builtins.print("This print should be removed.")
64 + assert True, "This print should be removed."
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
