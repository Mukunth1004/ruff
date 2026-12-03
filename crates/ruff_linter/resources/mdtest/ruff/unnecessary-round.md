# `unnecessary-round` (`RUF057`)

```toml
target-version = "py315"
lint.select = ["RUF057"]
```

## Rounding integer values

<!-- fmt:off -->

Rounding an integer literal with no `ndigits`, `None`, or a nonnegative literal is unnecessary
and safely removable. Negative or nonliteral `ndigits` values are accepted.

```py
inferred_int = 1
inferred_float = 1.



# snapshot: unnecessary-round
round(42)                                         # Error (safe)
# snapshot: unnecessary-round
round(42, None)                                   # Error (safe)
# snapshot: unnecessary-round
round(42, 2)                                      # Error (safe)
round(42, -2)                                     # No error
round(42, inferred_int)                           # No error
round(42, 3 + 4)                                  # No error
round(42, foo)                                    # No error
```

```snapshot
error[RUF057]: Value being rounded is already an integer
 --> src/mdtest_snippet.py:7:1
  |
7 | round(42)                                         # Error (safe)
  | ^^^^^^^^^
help: Remove unnecessary `round` call
  |
6 | # snapshot: unnecessary-round
  - round(42)                                         # Error (safe)
7 + 42                                         # Error (safe)
8 | # snapshot: unnecessary-round
  |


error[RUF057]: Value being rounded is already an integer
 --> src/mdtest_snippet.py:9:1
  |
9 | round(42, None)                                   # Error (safe)
  | ^^^^^^^^^^^^^^^
help: Remove unnecessary `round` call
   |
8  | # snapshot: unnecessary-round
   - round(42, None)                                   # Error (safe)
9  + 42                                   # Error (safe)
10 | # snapshot: unnecessary-round
   |


error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:11:1
   |
11 | round(42, 2)                                      # Error (safe)
   | ^^^^^^^^^^^^
help: Remove unnecessary `round` call
   |
10 | # snapshot: unnecessary-round
   - round(42, 2)                                      # Error (safe)
11 + 42                                      # Error (safe)
12 | round(42, -2)                                     # No error
   |
```

A floating-point input is not known to be unchanged by rounding.

```py


round(42.)                                        # No error
round(42., None)                                  # No error
round(42., 2)                                     # No error
round(42., -2)                                    # No error
round(42., inferred_int)                          # No error
round(42., 3 + 4)                                 # No error
round(42., foo)                                   # No error
```

An arithmetic expression known to be an integer receives the same safe fix.

```py


# snapshot: unnecessary-round
round(4 + 2)                                      # Error (safe)
# error: 1 [unnecessary-round] "Value being rounded is already an integer"
round(4 + 2, None)                                # Error (safe)
# error: 1 [unnecessary-round] "Value being rounded is already an integer"
round(4 + 2, 2)                                   # Error (safe)
round(4 + 2, -2)                                  # No error
round(4 + 2, inferred_int)                        # No error
round(4 + 2, 3 + 4)                               # No error
round(4 + 2, foo)                                 # No error
```

```snapshot
error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:28:1
   |
28 | round(4 + 2)                                      # Error (safe)
   | ^^^^^^^^^^^^
help: Remove unnecessary `round` call
   |
27 | # snapshot: unnecessary-round
   - round(4 + 2)                                      # Error (safe)
28 + 4 + 2                                      # Error (safe)
29 | # error: 1 [unnecessary-round] "Value being rounded is already an integer"
   |
```

Floating-point arithmetic is accepted.

```py


round(4. + 2.)                                    # No error
round(4. + 2., None)                              # No error
round(4. + 2., 2)                                 # No error
round(4. + 2., -2)                                # No error
round(4. + 2., inferred_int)                      # No error
round(4. + 2., 3 + 4)                             # No error
round(4. + 2., foo)                               # No error
```

An inferred integer binding is reported, but replacing the call is unsafe.

```py


# snapshot: unnecessary-round
round(inferred_int)                               # Error (unsafe)
# error: 1 [unnecessary-round] "Value being rounded is already an integer"
round(inferred_int, None)                         # Error (unsafe)
# error: 1 [unnecessary-round] "Value being rounded is already an integer"
round(inferred_int, 2)                            # Error (unsafe)
round(inferred_int, -2)                           # No error
round(inferred_int, inferred_int)                 # No error
round(inferred_int, 3 + 4)                        # No error
round(inferred_int, foo)                          # No error
```

```snapshot
error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:49:1
   |
49 | round(inferred_int)                               # Error (unsafe)
   | ^^^^^^^^^^^^^^^^^^^
help: Remove unnecessary `round` call
   |
48 | # snapshot: unnecessary-round
   - round(inferred_int)                               # Error (unsafe)
49 + inferred_int                               # Error (unsafe)
50 | # error: 1 [unnecessary-round] "Value being rounded is already an integer"
   |
note: This is an unsafe fix and may change runtime behavior
```

An inferred floating-point binding is accepted.

```py


round(inferred_float)                             # No error
round(inferred_float, None)                       # No error
round(inferred_float, 2)                          # No error
round(inferred_float, -2)                         # No error
round(inferred_float, inferred_int)               # No error
round(inferred_float, 3 + 4)                      # No error
round(inferred_float, foo)                        # No error
```

A value whose type is unknown is not reported.

```py


round(lorem)                                      # No error
round(lorem, None)                                # No error
round(lorem, 2)                                   # No error
round(lorem, -2)                                  # No error
round(lorem, inferred_int)                        # No error
round(lorem, 3 + 4)                               # No error
round(lorem, foo)                                 # No error
```

The fix retains parentheses around an argument spanning multiple lines
([#15598](https://github.com/astral-sh/ruff/issues/15598)).

```py

# snapshot: unnecessary-round
round(-
1)
# snapshot: unnecessary-round
round(1
*1
)
```

```snapshot
error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:78:1
   |
78 | / round(-
79 | | 1)
   | |__^
help: Remove unnecessary `round` call
   |
77 | # snapshot: unnecessary-round
   - round(-
78 + (-
79 | 1)
   |


error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:81:1
   |
81 | / round(1
82 | | *1
83 | | )
   | |_^
help: Remove unnecessary `round` call
   |
80 | # snapshot: unnecessary-round
   - round(1
   - *1
   - )
81 + (1
82 + *1)
83 |
   |
```

A comment inside the removed call makes the fix unsafe.

```py

# snapshot: unnecessary-round
round(# a comment
17
)
# snapshot: unnecessary-round
round(
    17 # a comment
)
```

```snapshot
error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:86:1
   |
86 | / round(# a comment
87 | | 17
88 | | )
   | |_^
help: Remove unnecessary `round` call
   |
85 | # snapshot: unnecessary-round
   - round(# a comment
86 | 17
   - )
87 | # snapshot: unnecessary-round
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:90:1
   |
90 | / round(
91 | |     17 # a comment
92 | | )
   | |_^
help: Remove unnecessary `round` call
   |
89 | # snapshot: unnecessary-round
   - round(
   -     17 # a comment
   - )
90 + 17
91 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Unpacked positional or keyword arguments can supply negative `ndigits`, so these calls are not
rewritten ([#21209](https://github.com/astral-sh/ruff/issues/21209)).

```py

print(round(125, **{"ndigits": -2}))
print(round(125, *[-2]))
```

An assignment expression remains parenthesized after the call is removed.

```py

# snapshot: unnecessary-round
round(value := 1)
```

```snapshot
error[RUF057]: Value being rounded is already an integer
  --> src/mdtest_snippet.py:98:1
   |
98 | round(value := 1)
   | ^^^^^^^^^^^^^^^^^
help: Remove unnecessary `round` call
   |
97 | # snapshot: unnecessary-round
   - round(value := 1)
98 + (value := 1)
99 |
   |
```

An integer literal still needs parentheses before attribute access.

```py

# snapshot: unnecessary-round
round(1).real
```

```snapshot
error[RUF057]: Value being rounded is already an integer
   --> src/mdtest_snippet.py:101:1
    |
101 | round(1).real
    | ^^^^^^^^
help: Remove unnecessary `round` call
    |
100 | # snapshot: unnecessary-round
    - round(1).real
101 + (1).real
102 |
    |
```

Parentheses keep the replacement separate from an adjacent keyword.

```py

# snapshot: unnecessary-round
round(1)and True
```

```snapshot
error[RUF057]: Value being rounded is already an integer
   --> src/mdtest_snippet.py:104:1
    |
104 | round(1)and True
    | ^^^^^^^^
help: Remove unnecessary `round` call
    |
103 | # snapshot: unnecessary-round
    - round(1)and True
104 + (1)and True
105 |
    |
```

Parentheses around the callee are removed along with the call.

```py

def parenthesized_callee():
    # snapshot: unnecessary-round
    return(round)(1)
```

```snapshot
error[RUF057]: Value being rounded is already an integer
   --> src/mdtest_snippet.py:108:11
    |
108 |     return(round)(1)
    |           ^^^^^^^^^^
help: Remove unnecessary `round` call
    |
107 |     # snapshot: unnecessary-round
    -     return(round)(1)
108 +     return(1)
109 |
    |
```

A comment within explicit argument parentheses is preserved, but the fix is unsafe.

```py

# snapshot: unnecessary-round
round((  # Keep the argument comment.
    1
))

```

```snapshot
error[RUF057]: Value being rounded is already an integer
   --> src/mdtest_snippet.py:111:1
    |
111 | / round((  # Keep the argument comment.
112 | |     1
113 | | ))
    | |__^
help: Remove unnecessary `round` call
    |
110 | # snapshot: unnecessary-round
    - round((  # Keep the argument comment.
111 + (  # Keep the argument comment.
112 |     1
    - ))
113 + )
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
