# `collapsible-else-if` (`PLR5501`)

```toml
target-version = "py315"
lint.select = ["PLR5501"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Collapsing an else-if branch

<!-- fmt:off -->

An ordinary `elif` branch is already flat and is accepted.

```py


def ok0():
    """Should not trigger on elif"""
    if 1:
        pass
    elif 2:
        pass

```

An `else` body with additional statements before or after its nested `if` cannot be collapsed.

```py

def ok1():
    """If the orelse has more than 1 item in it, shouldn't trigger"""
    if 1:
        pass
    else:
        print()
        if 1:
            pass


def ok2():
    """If the orelse has more than 1 item in it, shouldn't trigger"""
    if 1:
        pass
    else:
        if 1:
            pass
        print()


```

In this ordinary case, Ruff safely replaces an `else` containing only an `if` with `elif`.

```py
def not_ok0():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
        if 2:
            pass


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
  --> src/mdtest_snippet.py:35:5
   |
35 | /     else:
36 | |         if 2:
   | |________^
help: Convert to `elif`
   |
34 |     # snapshot: collapsible-else-if
   -     else:
   -         if 2:
   -             pass
35 +     elif 2:
36 +         pass
37 |
   |
```

A nested `else` can remain part of the resulting chain.

```py
def not_ok1():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
        if 2:
            pass
        else:
            pass


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
  --> src/mdtest_snippet.py:44:5
   |
44 | /     else:
45 | |         if 2:
   | |________^
help: Convert to `elif`
   |
43 |     # snapshot: collapsible-else-if
44 +     elif 2:
45 +         pass
46 |     else:
   -         if 2:
   -             pass
   -         else:
   -             pass
47 +         pass
48 |
   |
```

Comments inside the nested branch are retained by the safe fix.

```py
def not_ok1_with_comments():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
        # inner comment
        if 2:
            pass
        else:
            pass  # final pass comment


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
  --> src/mdtest_snippet.py:55:5
   |
55 | /     else:
56 | |         # inner comment
57 | |         if 2:
   | |________^
help: Convert to `elif`
   |
54 |     # snapshot: collapsible-else-if
55 +     # inner comment
56 +     elif 2:
57 +         pass
58 |     else:
   -         # inner comment
   -         if 2:
   -             pass
   -         else:
   -             pass  # final pass comment
59 +         pass  # final pass comment
60 |
   |
```

An existing `elif` chain can also end with a collapsible nested `if` ([Airflow
example](https://github.com/apache/airflow/blob/f1e1cdcc3b2826e68ba133f350300b5065bbca33/airflow/models/dag.py#L1737)).

```py
def not_ok2():
    if True:
        print(1)
    elif True:
        print(2)
    # snapshot: collapsible-else-if
    else:
        if True:
            print(3)
        else:
            print(4)


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
  --> src/mdtest_snippet.py:69:5
   |
69 | /     else:
70 | |         if True:
   | |________^
help: Convert to `elif`
   |
68 |     # snapshot: collapsible-else-if
69 +     elif True:
70 +         print(3)
71 |     else:
   -         if True:
   -             print(3)
   -         else:
   -             print(4)
72 +         print(4)
73 |
   |
```

Single-line `if` and `else` suites are preserved.

```py
def not_ok3():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
        if 2: pass
        else: pass


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
  --> src/mdtest_snippet.py:80:5
   |
80 | /     else:
81 | |         if 2: pass
   | |________^
help: Convert to `elif`
   |
79 |     # snapshot: collapsible-else-if
   -     else:
   -         if 2: pass
   -         else: pass
80 +     elif 2: pass
81 +     else: pass
82 |
   |
```

A single-line `if` can be followed by a multiline `else` suite.

```py
def not_ok4():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
        if 2: pass
        else:
            pass


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
  --> src/mdtest_snippet.py:89:5
   |
89 | /     else:
90 | |         if 2: pass
   | |________^
help: Convert to `elif`
   |
88 |     # snapshot: collapsible-else-if
89 +     elif 2: pass
90 |     else:
   -         if 2: pass
   -         else:
   -             pass
91 +         pass
92 |
   |
```

A multiline `if` can be followed by a single-line `else` suite.

```py
def not_ok5():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
        if 2:
            pass
        else: pass


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
   --> src/mdtest_snippet.py:99:5
    |
 99 | /     else:
100 | |         if 2:
    | |________^
help: Convert to `elif`
    |
98  |     # snapshot: collapsible-else-if
    -     else:
    -         if 2:
    -             pass
    -         else: pass
99  +     elif 2:
100 +         pass
101 +     else: pass
102 |
    |
```

Several contiguous inner comments are retained.

```py
def not_ok1_with_multiline_comments():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
        # inner comment which happens
        # to be longer than one line
        if 2:
            pass
        else:
            pass  # final pass comment


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
   --> src/mdtest_snippet.py:109:5
    |
109 | /     else:
110 | |         # inner comment which happens
111 | |         # to be longer than one line
112 | |         if 2:
    | |________^
help: Convert to `elif`
    |
108 |     # snapshot: collapsible-else-if
109 +     # inner comment which happens
110 +     # to be longer than one line
111 +     elif 2:
112 +         pass
113 |     else:
    -         # inner comment which happens
    -         # to be longer than one line
    -         if 2:
    -             pass
    -         else:
    -             pass  # final pass comment
114 +         pass  # final pass comment
115 |
    |
```

An over-indented inner comment is retained too.

```py
def not_ok1_with_deep_indented_comments():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
            # inner comment which happens to be overly indented
        if 2:
            pass
        else:
            pass  # final pass comment


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
   --> src/mdtest_snippet.py:122:5
    |
122 | /     else:
123 | |             # inner comment which happens to be overly indented
124 | |         if 2:
    | |________^
help: Convert to `elif`
    |
121 |     # snapshot: collapsible-else-if
122 +     # inner comment which happens to be overly indented
123 +     elif 2:
124 +         pass
125 |     else:
    -             # inner comment which happens to be overly indented
    -         if 2:
    -             pass
    -         else:
    -             pass  # final pass comment
126 +         pass  # final pass comment
127 |
    |
```

A shallow-indented comment still belongs to the source being rearranged.

```py
def not_ok1_with_shallow_indented_comments():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
    # inner comment which happens to be under indented
        if 2:
            pass
        else:
            pass  # final pass comment


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
   --> src/mdtest_snippet.py:134:5
    |
134 | /     else:
135 | |     # inner comment which happens to be under indented
136 | |         if 2:
    | |________^
help: Convert to `elif`
    |
133 |     # snapshot: collapsible-else-if
    -     else:
134 |     # inner comment which happens to be under indented
    -         if 2:
    -             pass
    -         else:
    -             pass  # final pass comment
135 +     elif 2:
136 +         pass
137 +     else:
138 +         pass  # final pass comment
139 |
    |
```

Mixed comment indentation is handled without dropping the comments.

```py
def not_ok1_with_mixed_indented_comments():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:
            # inner comment which has mixed
        # indentation levels
                # which is pretty weird
        if 2:
            pass
        else:
            pass  # final pass comment


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
   --> src/mdtest_snippet.py:146:5
    |
146 | /     else:
147 | |             # inner comment which has mixed
148 | |         # indentation levels
149 | |                 # which is pretty weird
150 | |         if 2:
    | |________^
help: Convert to `elif`
    |
145 |     # snapshot: collapsible-else-if
    -     else:
    -             # inner comment which has mixed
146 +     # inner comment which has mixed
147 |         # indentation levels
    -                 # which is pretty weird
    -         if 2:
    -             pass
    -         else:
    -             pass  # final pass comment
148 +         # which is pretty weird
149 +     elif 2:
150 +         pass
151 +     else:
152 +         pass  # final pass comment
153 |
    |
```

A comment attached to the removed outer `else:` makes the fix unsafe.

```py
def not_ok1_with_else_line_comment(a, b):
    if a:
        return 1
    # snapshot: collapsible-else-if
    else:  # explain the fallback
        if b:
            return 2
        else:
            return 3


```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
   --> src/mdtest_snippet.py:160:5
    |
160 | /     else:  # explain the fallback
161 | |         if b:
    | |________^
help: Convert to `elif`
    |
159 |     # snapshot: collapsible-else-if
    -     else:  # explain the fallback
    -         if b:
    -             return 2
    -         else:
    -             return 3
160 +     elif b:
161 +         return 2
162 +     else:
163 +         return 3
164 |
    |
note: This is an unsafe fix and may change runtime behavior
```

The unsafe case can also include a separate inner comment.

```py
def not_ok1_with_else_line_and_inner_comments():
    if 1:
        pass
    # snapshot: collapsible-else-if
    else:  # else line comment
        # inner comment
        if 2:
            pass
        else:
            pass  # final pass comment

```

```snapshot
error[PLR5501]: Use `elif` instead of `else` then `if`, to reduce indentation
   --> src/mdtest_snippet.py:171:5
    |
171 | /     else:  # else line comment
172 | |         # inner comment
173 | |         if 2:
    | |________^
help: Convert to `elif`
    |
170 |     # snapshot: collapsible-else-if
    -     else:  # else line comment
    -         # inner comment
    -         if 2:
    -             pass
    -         else:
    -             pass  # final pass comment
171 +     # inner comment
172 +     elif 2:
173 +         pass
174 +     else:
175 +         pass  # final pass comment
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
