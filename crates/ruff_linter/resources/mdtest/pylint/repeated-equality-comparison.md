# `repeated-equality-comparison` (`PLR1714`)

```toml
target-version = "py315"
lint.select = ["PLR1714"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Merging repeated comparisons

<!-- fmt:off -->

Repeated equality tests joined by `or` can become an `in` test. Inequality tests joined by `and` can
become `not in`. Ruff marks these fixes unsafe.

```py
# snapshot: repeated-equality-comparison
foo == "a" or foo == "b"

# snapshot: repeated-equality-comparison
foo != "a" and foo != "b"

# snapshot: repeated-equality-comparison
foo == "a" or foo == "b" or foo == "c"

# snapshot: repeated-equality-comparison
foo != "a" and foo != "b" and foo != "c"

```

```snapshot
error[PLR1714]: Consider merging multiple comparisons: `foo in {"a", "b"}`.
 --> src/mdtest_snippet.py:2:1
  |
2 | foo == "a" or foo == "b"
  | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
  |
1 | # snapshot: repeated-equality-comparison
  - foo == "a" or foo == "b"
2 + foo in {"a", "b"}
3 |
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo not in {"a", "b"}`.
 --> src/mdtest_snippet.py:5:1
  |
5 | foo != "a" and foo != "b"
  | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
  |
4 | # snapshot: repeated-equality-comparison
  - foo != "a" and foo != "b"
5 + foo not in {"a", "b"}
6 |
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {"a", "b", "c"}`.
 --> src/mdtest_snippet.py:8:1
  |
8 | foo == "a" or foo == "b" or foo == "c"
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
  |
7 | # snapshot: repeated-equality-comparison
  - foo == "a" or foo == "b" or foo == "c"
8 + foo in {"a", "b", "c"}
9 |
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo not in {"a", "b", "c"}`.
  --> src/mdtest_snippet.py:11:1
   |
11 | foo != "a" and foo != "b" and foo != "c"
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
10 | # snapshot: repeated-equality-comparison
   - foo != "a" and foo != "b" and foo != "c"
11 + foo not in {"a", "b", "c"}
12 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Comparisons in either operand order are recognized. When compared values may not be hashable, Ruff
uses a tuple and suggests a set if appropriate.

```py
# snapshot: repeated-equality-comparison
foo == a or foo == "b" or foo == 3  # Mixed types.

# snapshot: repeated-equality-comparison
"a" == foo or "b" == foo or "c" == foo

# snapshot: repeated-equality-comparison
"a" != foo and "b" != foo and "c" != foo

# snapshot: repeated-equality-comparison
"a" == foo or foo == "b" or "c" == foo

# snapshot: repeated-equality-comparison
foo == bar or baz == foo or qux == foo
```

```snapshot
error[PLR1714]: Consider merging multiple comparisons: `foo in (a, "b", 3)`. Use a `set` if the elements are hashable.
  --> src/mdtest_snippet.py:14:1
   |
14 | foo == a or foo == "b" or foo == 3  # Mixed types.
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
13 | # snapshot: repeated-equality-comparison
   - foo == a or foo == "b" or foo == 3  # Mixed types.
14 + foo in (a, "b", 3)  # Mixed types.
15 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {"a", "b", "c"}`.
  --> src/mdtest_snippet.py:17:1
   |
17 | "a" == foo or "b" == foo or "c" == foo
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
16 | # snapshot: repeated-equality-comparison
   - "a" == foo or "b" == foo or "c" == foo
17 + foo in {"a", "b", "c"}
18 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo not in {"a", "b", "c"}`.
  --> src/mdtest_snippet.py:20:1
   |
20 | "a" != foo and "b" != foo and "c" != foo
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
19 | # snapshot: repeated-equality-comparison
   - "a" != foo and "b" != foo and "c" != foo
20 + foo not in {"a", "b", "c"}
21 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {"a", "b", "c"}`.
  --> src/mdtest_snippet.py:23:1
   |
23 | "a" == foo or foo == "b" or "c" == foo
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
22 | # snapshot: repeated-equality-comparison
   - "a" == foo or foo == "b" or "c" == foo
23 + foo in {"a", "b", "c"}
24 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in (bar, baz, qux)`. Use a `set` if the elements are hashable.
  --> src/mdtest_snippet.py:26:1
   |
26 | foo == bar or baz == foo or qux == foo
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
25 | # snapshot: repeated-equality-comparison
   - foo == bar or baz == foo or qux == foo
26 + foo in (bar, baz, qux)
27 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Ruff can identify different repeated targets in the same expression and can merge comparisons of the
same attribute.

```py

# snapshot: repeated-equality-comparison
foo == "a" or "b" == foo or foo == "c"

# snapshot: repeated-equality-comparison
foo != "a" and "b" != foo and foo != "c"

# snapshot: repeated-equality-comparison
# snapshot: repeated-equality-comparison
foo == "a" or foo == "b" or "c" == bar or "d" == bar  # Multiple targets

# snapshot: repeated-equality-comparison
foo.bar == "a" or foo.bar == "b"  # Attributes.

```

```snapshot
error[PLR1714]: Consider merging multiple comparisons: `foo in {"a", "b", "c"}`.
  --> src/mdtest_snippet.py:29:1
   |
29 | foo == "a" or "b" == foo or foo == "c"
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
28 | # snapshot: repeated-equality-comparison
   - foo == "a" or "b" == foo or foo == "c"
29 + foo in {"a", "b", "c"}
30 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo not in {"a", "b", "c"}`.
  --> src/mdtest_snippet.py:32:1
   |
32 | foo != "a" and "b" != foo and foo != "c"
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
31 | # snapshot: repeated-equality-comparison
   - foo != "a" and "b" != foo and foo != "c"
32 + foo not in {"a", "b", "c"}
33 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `bar in {"c", "d"}`.
  --> src/mdtest_snippet.py:36:1
   |
36 | foo == "a" or foo == "b" or "c" == bar or "d" == bar  # Multiple targets
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
35 | # snapshot: repeated-equality-comparison
   - foo == "a" or foo == "b" or "c" == bar or "d" == bar  # Multiple targets
36 + foo == "a" or foo == "b" or bar in {"c", "d"}  # Multiple targets
37 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {"a", "b"}`.
  --> src/mdtest_snippet.py:36:1
   |
36 | foo == "a" or foo == "b" or "c" == bar or "d" == bar  # Multiple targets
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
35 | # snapshot: repeated-equality-comparison
   - foo == "a" or foo == "b" or "c" == bar or "d" == bar  # Multiple targets
36 + foo in {"a", "b"} or "c" == bar or "d" == bar  # Multiple targets
37 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo.bar in {"a", "b"}`.
  --> src/mdtest_snippet.py:39:1
   |
39 | foo.bar == "a" or foo.bar == "b"  # Attributes.
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
38 | # snapshot: repeated-equality-comparison
   - foo.bar == "a" or foo.bar == "b"  # Attributes.
39 + foo.bar in {"a", "b"}  # Attributes.
40 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Mixed operators, calls, subscripts, chained comparisons, self-comparisons, and existing membership
tests are not merged.

```py
foo == "a" and foo == "b" and foo == "c"  # `and` mixed with `==`.

foo != "a" or foo != "b" or foo != "c"  # `or` mixed with `!=`.

foo == a or foo == b() or foo == c  # Call expression.

foo != a or foo() != b or foo != c  # Call expression.

foo in {"a", "b", "c"}  # Uses membership test already.

foo not in {"a", "b", "c"}  # Uses membership test already.

foo == "a"  # Single comparison.

foo != "a"  # Single comparison.

foo == "a" == "b" or foo == "c"  # Multiple comparisons.

foo == bar == "b" or foo == "c"  # Multiple comparisons.

foo == foo or foo == bar  # Self-comparison.

foo[0] == "a" or foo[0] == "b"  # Subscripts.

foo() == "a" or foo() == "b"  # Calls.

```

Comparisons of `sys.platform` are not merged. With nested or mixed boolean operators, only the
compatible subexpressions are reported.

```py
import sys

sys.platform == "win32" or sys.platform == "emscripten"  # sys attributes

foo == "a" or "c" == bar or foo == "b" or "d" == bar  # Multiple targets

# snapshot: repeated-equality-comparison
foo == "a" or ("c" == bar or "d" == bar) or foo == "b"  # Multiple targets

# snapshot: repeated-equality-comparison
# snapshot: repeated-equality-comparison
foo == "a" or foo == "b" or "c" != bar and "d" != bar  # Multiple targets

# snapshot: repeated-equality-comparison
foo == "a" or ("c" != bar and "d" != bar) or foo == "b"  # Multiple targets

foo == "a" and "c" != bar or foo == "b" and "d" != bar  # Multiple targets

```

```snapshot
error[PLR1714]: Consider merging multiple comparisons: `bar in {"c", "d"}`.
  --> src/mdtest_snippet.py:74:16
   |
74 | foo == "a" or ("c" == bar or "d" == bar) or foo == "b"  # Multiple targets
   |                ^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
73 | # snapshot: repeated-equality-comparison
   - foo == "a" or ("c" == bar or "d" == bar) or foo == "b"  # Multiple targets
74 + foo == "a" or (bar in {"c", "d"}) or foo == "b"  # Multiple targets
75 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {"a", "b"}`.
  --> src/mdtest_snippet.py:78:1
   |
78 | foo == "a" or foo == "b" or "c" != bar and "d" != bar  # Multiple targets
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
77 | # snapshot: repeated-equality-comparison
   - foo == "a" or foo == "b" or "c" != bar and "d" != bar  # Multiple targets
78 + foo in {"a", "b"} or "c" != bar and "d" != bar  # Multiple targets
79 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `bar not in {"c", "d"}`.
  --> src/mdtest_snippet.py:78:29
   |
78 | foo == "a" or foo == "b" or "c" != bar and "d" != bar  # Multiple targets
   |                             ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
77 | # snapshot: repeated-equality-comparison
   - foo == "a" or foo == "b" or "c" != bar and "d" != bar  # Multiple targets
78 + foo == "a" or foo == "b" or bar not in {"c", "d"}  # Multiple targets
79 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `bar not in {"c", "d"}`.
  --> src/mdtest_snippet.py:81:16
   |
81 | foo == "a" or ("c" != bar and "d" != bar) or foo == "b"  # Multiple targets
   |                ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
80 | # snapshot: repeated-equality-comparison
   - foo == "a" or ("c" != bar and "d" != bar) or foo == "b"  # Multiple targets
81 + foo == "a" or (bar not in {"c", "d"}) or foo == "b"  # Multiple targets
82 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Distinct literal spellings remain in the suggested set even when Python compares their values equal.
A wholly repeated comparison is not reported, but a longer sequence with another distinct value can
be merged.

```py
# snapshot: repeated-equality-comparison
foo == 1 or foo == True # Different types, same hashed value

# snapshot: repeated-equality-comparison
foo == 1 or foo == 1.0 # Different types, same hashed value

# snapshot: repeated-equality-comparison
foo == False or foo == 0 # Different types, same hashed value

# snapshot: repeated-equality-comparison
foo == 0.0 or foo == 0j # Different types, same hashed value

foo == "bar" or foo == "bar" # All members identical

# snapshot: repeated-equality-comparison
foo == "bar" or foo == "bar" or foo == "buzz" # All but one members identical

```

```snapshot
error[PLR1714]: Consider merging multiple comparisons: `foo in {1, True}`.
  --> src/mdtest_snippet.py:86:1
   |
86 | foo == 1 or foo == True # Different types, same hashed value
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
85 | # snapshot: repeated-equality-comparison
   - foo == 1 or foo == True # Different types, same hashed value
86 + foo in {1, True} # Different types, same hashed value
87 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {1, 1.0}`.
  --> src/mdtest_snippet.py:89:1
   |
89 | foo == 1 or foo == 1.0 # Different types, same hashed value
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
88 | # snapshot: repeated-equality-comparison
   - foo == 1 or foo == 1.0 # Different types, same hashed value
89 + foo in {1, 1.0} # Different types, same hashed value
90 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {False, 0}`.
  --> src/mdtest_snippet.py:92:1
   |
92 | foo == False or foo == 0 # Different types, same hashed value
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
91 | # snapshot: repeated-equality-comparison
   - foo == False or foo == 0 # Different types, same hashed value
92 + foo in {False, 0} # Different types, same hashed value
93 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {0.0, 0j}`.
  --> src/mdtest_snippet.py:95:1
   |
95 | foo == 0.0 or foo == 0j # Different types, same hashed value
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
   |
94 | # snapshot: repeated-equality-comparison
   - foo == 0.0 or foo == 0j # Different types, same hashed value
95 + foo in {0.0, 0j} # Different types, same hashed value
96 |
   |
note: This is an unsafe fix and may change runtime behavior


error[PLR1714]: Consider merging multiple comparisons: `foo in {"bar", "bar", "buzz"}`.
   --> src/mdtest_snippet.py:100:1
    |
100 | foo == "bar" or foo == "bar" or foo == "buzz" # All but one members identical
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Merge multiple comparisons
    |
99  | # snapshot: repeated-equality-comparison
    - foo == "bar" or foo == "bar" or foo == "buzz" # All but one members identical
100 + foo in {"bar", "bar", "buzz"} # All but one members identical
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
