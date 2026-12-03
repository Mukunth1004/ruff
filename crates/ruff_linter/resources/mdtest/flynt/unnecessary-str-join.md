# `unnecessary-str-join` (`FLY002`)

```toml
target-version = "py315"
lint.select = ["FLY002"]
```

## Fixed-length joins and interpolated strings

A literal separator and a fixed-length list can be replaced with an interpolated string. Literal
pieces stay outside replacement fields, and an empty separator adds no characters.

```py
import secrets
from random import random, choice

a = "Hello"
ok1 = " ".join([a, " World"])  # snapshot: unnecessary-str-join
ok2 = "".join(["Finally, ", a, " World"])  # snapshot: unnecessary-str-join
```

```snapshot
error[FLY002]: Consider `f"{a}  World"` instead of string join
 --> src/mdtest_snippet.py:5:7
  |
5 | ok1 = " ".join([a, " World"])  # snapshot: unnecessary-str-join
  |       ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{a}  World"`
  |
4 | a = "Hello"
  - ok1 = " ".join([a, " World"])  # snapshot: unnecessary-str-join
5 + ok1 = f"{a}  World"  # snapshot: unnecessary-str-join
6 | ok2 = "".join(["Finally, ", a, " World"])  # snapshot: unnecessary-str-join
  |
note: This is an unsafe fix and may change runtime behavior


error[FLY002]: Consider `f"Finally, {a} World"` instead of string join
 --> src/mdtest_snippet.py:6:7
  |
6 | ok2 = "".join(["Finally, ", a, " World"])  # snapshot: unnecessary-str-join
  |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `f"Finally, {a} World"`
  |
5 | ok1 = " ".join([a, " World"])  # snapshot: unnecessary-str-join
  - ok2 = "".join(["Finally, ", a, " World"])  # snapshot: unnecessary-str-join
6 + ok2 = f"Finally, {a} World"  # snapshot: unnecessary-str-join
7 | ok3 = "x".join(("1", "2", "3"))  # snapshot: unnecessary-str-join
  |
note: This is an unsafe fix and may change runtime behavior
```

When every element is a string literal, the fix folds a tuple into a plain string literal instead.

```py
ok3 = "x".join(("1", "2", "3"))  # snapshot: unnecessary-str-join
```

```snapshot
error[FLY002]: Consider `"1x2x3"` instead of string join
 --> src/mdtest_snippet.py:7:7
  |
7 | ok3 = "x".join(("1", "2", "3"))  # snapshot: unnecessary-str-join
  |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"1x2x3"`
  |
6 | ok2 = "".join(["Finally, ", a, " World"])  # snapshot: unnecessary-str-join
  - ok3 = "x".join(("1", "2", "3"))  # snapshot: unnecessary-str-join
7 + ok3 = "1x2x3"  # snapshot: unnecessary-str-join
8 | ok4 = "y".join([1, 2, 3])  # snapshot: unnecessary-str-join
  |
note: This is an unsafe fix and may change runtime behavior
```

The fix is unsafe: interpolation can format non-string values, whereas the original join would raise
an error for them.

```py
ok4 = "y".join([1, 2, 3])  # snapshot: unnecessary-str-join
```

```snapshot
error[FLY002]: Consider `f"{1}y{2}y{3}"` instead of string join
 --> src/mdtest_snippet.py:8:7
  |
8 | ok4 = "y".join([1, 2, 3])  # snapshot: unnecessary-str-join
  |       ^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{1}y{2}y{3}"`
  |
7 | ok3 = "x".join(("1", "2", "3"))  # snapshot: unnecessary-str-join
  - ok4 = "y".join([1, 2, 3])  # snapshot: unnecessary-str-join
8 + ok4 = f"{1}y{2}y{3}"  # snapshot: unnecessary-str-join
9 | ok5 = "a".join([random(), random()])  # snapshot: unnecessary-str-join
  |
note: This is an unsafe fix and may change runtime behavior
```

Simple function and attribute calls can become replacement fields without duplicating the calls.

<!-- fmt:off -->

```py
ok5 = "a".join([random(), random()])  # snapshot: unnecessary-str-join
ok6 = "a".join([secrets.token_urlsafe(), secrets.token_hex()])  # snapshot: unnecessary-str-join
```

```snapshot
error[FLY002]: Consider `f"{random()}a{random()}"` instead of string join
 --> src/mdtest_snippet.py:9:7
  |
9 | ok5 = "a".join([random(), random()])  # snapshot: unnecessary-str-join
  |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{random()}a{random()}"`
   |
8  | ok4 = "y".join([1, 2, 3])  # snapshot: unnecessary-str-join
   - ok5 = "a".join([random(), random()])  # snapshot: unnecessary-str-join
9  + ok5 = f"{random()}a{random()}"  # snapshot: unnecessary-str-join
10 | ok6 = "a".join([secrets.token_urlsafe(), secrets.token_hex()])  # snapshot: unnecessary-str-join
   |
note: This is an unsafe fix and may change runtime behavior


error[FLY002]: Consider `f"{secrets.token_urlsafe()}a{secrets.token_hex()}"` instead of string join
  --> src/mdtest_snippet.py:10:7
   |
10 | ok6 = "a".join([secrets.token_urlsafe(), secrets.token_hex()])  # snapshot: unnecessary-str-join
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{secrets.token_urlsafe()}a{secrets.token_hex()}"`
   |
9  | ok5 = "a".join([random(), random()])  # snapshot: unnecessary-str-join
   - ok6 = "a".join([secrets.token_urlsafe(), secrets.token_hex()])  # snapshot: unnecessary-str-join
10 + ok6 = f"{secrets.token_urlsafe()}a{secrets.token_hex()}"  # snapshot: unnecessary-str-join
11 | nok1 = "x".join({"4", "5", "yee"})  # ok
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Sets, nonliteral separators, nonliteral iterables, starred elements, calls with arguments, generators,
and existing f-strings are not converted.

```py
nok1 = "x".join({"4", "5", "yee"})  # ok
nok2 = a.join(["1", "2", "3"])  # ok
nok3 = "a".join(a)  # ok
nok4 = "a".join([a, a, *a])  # ok
nok5 = "a".join([choice("flarp")])  # ok
nok6 = "a".join(x for x in "feefoofum")  # ok
nok7 = "a".join([f"foo{8}", "bar"])  # ok
```

If the join immediately follows `return`, the replacement inserts the space needed to separate the
keyword from the expression. See
[#7197](https://github.com/astral-sh/ruff/issues/7197).

<!-- fmt:off -->

```py
def create_file_public_url(url, filename):
    return''.join([url, filename])  # snapshot: unnecessary-str-join
```

```snapshot
error[FLY002]: Consider `f"{url}{filename}"` instead of string join
  --> src/mdtest_snippet.py:19:11
   |
19 |     return''.join([url, filename])  # snapshot: unnecessary-str-join
   |           ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{url}{filename}"`
   |
18 | def create_file_public_url(url, filename):
   -     return''.join([url, filename])  # snapshot: unnecessary-str-join
19 +     return f"{url}{filename}"  # snapshot: unnecessary-str-join
20 | nok10 = "".join((foo, '"'))  # snapshot: unnecessary-str-join
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

The fix chooses a delimiter that does not conflict with a literal quote in the joined elements. If
both quote styles appear, the rule leaves the join unchanged. See
[#19837](https://github.com/astral-sh/ruff/issues/19837).

<!-- fmt:off -->

```py
nok10 = "".join((foo, '"'))  # snapshot: unnecessary-str-join
nok11 = ''.join((foo, "'"))  # snapshot: unnecessary-str-join
```

```snapshot
error[FLY002]: Consider `f'{foo}"'` instead of string join
  --> src/mdtest_snippet.py:20:9
   |
20 | nok10 = "".join((foo, '"'))  # snapshot: unnecessary-str-join
   |         ^^^^^^^^^^^^^^^^^^^
help: Replace with `f'{foo}"'`
   |
19 |     return''.join([url, filename])  # snapshot: unnecessary-str-join
   - nok10 = "".join((foo, '"'))  # snapshot: unnecessary-str-join
20 + nok10 = f'{foo}"'  # snapshot: unnecessary-str-join
21 | nok11 = ''.join((foo, "'"))  # snapshot: unnecessary-str-join
   |
note: This is an unsafe fix and may change runtime behavior


error[FLY002]: Consider `f"{foo}'"` instead of string join
  --> src/mdtest_snippet.py:21:9
   |
21 | nok11 = ''.join((foo, "'"))  # snapshot: unnecessary-str-join
   |         ^^^^^^^^^^^^^^^^^^^
help: Replace with `f"{foo}'"`
   |
20 | nok10 = "".join((foo, '"'))  # snapshot: unnecessary-str-join
   - nok11 = ''.join((foo, "'"))  # snapshot: unnecessary-str-join
21 + nok11 = f"{foo}'"  # snapshot: unnecessary-str-join
22 | nok12 = ''.join([foo, "'", '"'])  # ok
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
nok12 = ''.join([foo, "'", '"'])  # ok
nok13 = "".join([foo, "'", '"'])  # ok
```

<!-- fmt:on -->

## Newlines in raw string literals

Joining string literals with a newline produces a raw triple-quoted literal when the first element
is raw. Because the replacement spans multiple lines, the diagnostic and help use the generic
f-string wording. If both triple-quote delimiters occur in the content, no valid raw delimiter can
be chosen, so the rule leaves the join unchanged. See [#19887](https://github.com/astral-sh/ruff/issues/19887).

<!-- fmt:off -->

```py
nok8 = '\n'.join([r'line1','line2'])  # snapshot: unnecessary-str-join
```

```snapshot
error[FLY002]: Consider f-string instead of string join
 --> src/mdtest_snippet.py:1:8
  |
1 | nok8 = '\n'.join([r'line1','line2'])  # snapshot: unnecessary-str-join
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with f-string
  |
  - nok8 = '\n'.join([r'line1','line2'])  # snapshot: unnecessary-str-join
1 + nok8 = r'''line1
2 + line2'''  # snapshot: unnecessary-str-join
3 | nok9 = '\n'.join([r"raw string", '<""">', "<'''>"])  # ok
  |
note: This is an unsafe fix and may change runtime behavior
```

```py
nok9 = '\n'.join([r"raw string", '<""">', "<'''>"])  # ok
```

<!-- fmt:on -->
