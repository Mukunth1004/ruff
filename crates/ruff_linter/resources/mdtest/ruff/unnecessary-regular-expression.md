# `unnecessary-regular-expression` (`RUF055`)

```toml
target-version = "py315"
lint.preview = true
lint.select = ["RUF055"]
```

## `re.prefixmatch`

`re.prefixmatch` anchors its pattern at the start of the string, so a plain string pattern used in
a truth-value context can be replaced with `str.startswith`.

```py
import re

source = "abc"

if re.prefixmatch("abc", source):  # snapshot: unnecessary-regular-expression
    pass

# A match object used outside a truth-value context cannot be replaced.
re.prefixmatch("abc", source)
```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
 --> src/mdtest_snippet.py:5:4
  |
5 | if re.prefixmatch("abc", source):  # snapshot: unnecessary-regular-expression
  |    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `source.startswith("abc")`
  |
4 |
  - if re.prefixmatch("abc", source):  # snapshot: unnecessary-regular-expression
5 + if source.startswith("abc"):  # snapshot: unnecessary-regular-expression
6 |     pass
  |
```

## Plain patterns and string methods

<!-- fmt:off -->

A literal pattern without regular-expression metacharacters can use a string method instead.

```py
import re

s = "str"

# snapshot: unnecessary-regular-expression
re.sub("abc", "", s)


```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
 --> src/mdtest_snippet.py:6:1
  |
6 | re.sub("abc", "", s)
  | ^^^^^^^^^^^^^^^^^^^^
help: Replace with `s.replace("abc", "")`
  |
5 | # snapshot: unnecessary-regular-expression
  - re.sub("abc", "", s)
6 + s.replace("abc", "")
7 |
  |
```

A callable replacement is outside this check.

```py
def dashrepl(matchobj):
    if matchobj.group(0) == "-":
        return " "
    else:
        return "-"


re.sub("-", dashrepl, "pro----gram-files")

```

A match used as an `if` condition can use `startswith`; retaining the match object or using an
assignment expression is accepted.

```py
# snapshot: unnecessary-regular-expression
if re.match("abc", s):
    pass
if m := re.match("abc", s):  # this should *not* be replaced
    pass
re.match("abc", s)  # this should not be replaced because match returns a Match

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:19:4
   |
19 | if re.match("abc", s):
   |    ^^^^^^^^^^^^^^^^^^
help: Replace with `s.startswith("abc")`
   |
18 | # snapshot: unnecessary-regular-expression
   - if re.match("abc", s):
19 + if s.startswith("abc"):
20 |     pass
   |
```

A search used as a condition becomes a membership test. A search whose match object is used
directly is accepted.

```py
# snapshot: unnecessary-regular-expression
if re.search("abc", s):
    pass
re.search("abc", s)  # this should not be replaced

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:26:4
   |
26 | if re.search("abc", s):
   |    ^^^^^^^^^^^^^^^^^^^
help: Replace with `"abc" in s`
   |
25 | # snapshot: unnecessary-regular-expression
   - if re.search("abc", s):
26 + if "abc" in s:
27 |     pass
   |
```

A full match used as a condition becomes a string comparison.

```py
# snapshot: unnecessary-regular-expression
if re.fullmatch("abc", s):
    pass
re.fullmatch("abc", s)  # this should not be replaced

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:31:4
   |
31 | if re.fullmatch("abc", s):
   |    ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `s == "abc"`
   |
30 | # snapshot: unnecessary-regular-expression
   - if re.fullmatch("abc", s):
31 + if s == "abc":
32 |     pass
   |
```

A plain split pattern becomes a string `split` call.

```py
# snapshot: unnecessary-regular-expression
re.split("abc", s)

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:36:1
   |
36 | re.split("abc", s)
   | ^^^^^^^^^^^^^^^^^^
help: Replace with `s.split("abc")`
   |
35 | # snapshot: unnecessary-regular-expression
   - re.split("abc", s)
36 + s.split("abc")
37 |
   |
```

Patterns containing regular-expression metacharacters are not replaced.

```py
re.sub("ab[c]", "", s)
re.match("ab[c]", s)
re.search("ab[c]", s)
re.fullmatch("ab[c]", s)
re.split("ab[c]", s)

```

The same applies to punctuation, quantifiers, groups, alternatives, and escapes in raw patterns.

```py
re.sub(r"abc.", "", s)
re.sub(r"^abc", "", s)
re.sub(r"abc$", "", s)
re.sub(r"abc*", "", s)
re.sub(r"abc+", "", s)
re.sub(r"abc?", "", s)
re.sub(r"abc{2,3}", "", s)
re.sub(r"abc\n", "", s)  # this one could be fixed but is not currently
re.sub(r"abc|def", "", s)
re.sub(r"(a)bc", "", s)
re.sub(r"a)bc", "", s)  # https://github.com/astral-sh/ruff/issues/15316

```

Extra flags or a split limit prevent the replacement.

```py
re.sub("abc", "", s, flags=re.A)
re.match("abc", s, flags=re.I)
re.search("abc", s, flags=re.L)
re.fullmatch("abc", s, flags=re.M)
re.split("abc", s, maxsplit=2)

```

Removing comments inside the replaced call makes its fix unsafe.

```py
# snapshot: unnecessary-regular-expression
re.sub(
    # pattern
    "abc",
    # repl
    "",
    s,  # string
)

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:63:1
   |
63 | / re.sub(
64 | |     # pattern
65 | |     "abc",
66 | |     # repl
67 | |     "",
68 | |     s,  # string
69 | | )
   | |_^
help: Replace with `s.replace("abc", "")`
   |
62 | # snapshot: unnecessary-regular-expression
   - re.sub(
   -     # pattern
   -     "abc",
   -     # repl
   -     "",
   -     s,  # string
   - )
63 + s.replace("abc", "")
64 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Backreferences and unsupported replacement escapes are accepted.

```py
re.sub(r"a", r"\g<0>\g<0>\g<0>", "a")
re.sub(r"a", r"\1", "a")
re.sub(r"a", r"\s", "a")
```

A processed newline has a safe string-method fix. A raw newline replacement is reported without a fix.

```py
# snapshot: unnecessary-regular-expression
re.sub(r"a", "\n", "a")
# snapshot: unnecessary-regular-expression
re.sub(r"a", r"\n", "a")
```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:75:1
   |
75 | re.sub(r"a", "\n", "a")
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"a".replace(r"a", "\n")`
   |
74 | # snapshot: unnecessary-regular-expression
   - re.sub(r"a", "\n", "a")
75 + "a".replace(r"a", "\n")
76 | # snapshot: unnecessary-regular-expression
   |


error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:77:1
   |
77 | re.sub(r"a", r"\n", "a")
   | ^^^^^^^^^^^^^^^^^^^^^^^^
```

A raw bell replacement is also reported without a fix.

```py
# snapshot: unnecessary-regular-expression
re.sub(r"a", r"\a", "a")
```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:79:1
   |
79 | re.sub(r"a", r"\a", "a")
   | ^^^^^^^^^^^^^^^^^^^^^^^^
```

Escaped punctuation retains its replacement spelling in both ordinary and raw strings.

```py
# snapshot: unnecessary-regular-expression
re.sub(r"a", "\?", "a")
# snapshot: unnecessary-regular-expression
re.sub(r"a", r"\?", "a")
```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:81:1
   |
81 | re.sub(r"a", "\?", "a")
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"a".replace(r"a", "\\?")`
   |
80 | # snapshot: unnecessary-regular-expression
   - re.sub(r"a", "\?", "a")
81 + "a".replace(r"a", "\\?")
82 | # snapshot: unnecessary-regular-expression
   |


error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:83:1
   |
83 | re.sub(r"a", r"\?", "a")
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"a".replace(r"a", r"\?")`
   |
82 | # snapshot: unnecessary-regular-expression
   - re.sub(r"a", r"\?", "a")
83 + "a".replace(r"a", r"\?")
84 | # snapshot: unnecessary-regular-expression
   |
```

Raw-string quoting style is preserved in the replacement.

```py
# snapshot: unnecessary-regular-expression
re.sub(r'abc', "", s)
# snapshot: unnecessary-regular-expression
re.sub(r"""abc""", "", s)
# snapshot: unnecessary-regular-expression
re.sub(r'''abc''', "", s)

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:85:1
   |
85 | re.sub(r'abc', "", s)
   | ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `s.replace(r'abc', "")`
   |
84 | # snapshot: unnecessary-regular-expression
   - re.sub(r'abc', "", s)
85 + s.replace(r'abc', "")
86 | # snapshot: unnecessary-regular-expression
   |


error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:87:1
   |
87 | re.sub(r"""abc""", "", s)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `s.replace(r"""abc""", "")`
   |
86 | # snapshot: unnecessary-regular-expression
   - re.sub(r"""abc""", "", s)
87 + s.replace(r"""abc""", "")
88 | # snapshot: unnecessary-regular-expression
   |


error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:89:1
   |
89 | re.sub(r'''abc''', "", s)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `s.replace(r'''abc''', "")`
   |
88 | # snapshot: unnecessary-regular-expression
   - re.sub(r'''abc''', "", s)
89 + s.replace(r'''abc''', "")
90 |
   |
```

An empty split pattern is accepted: `str.split("")` would raise while `re.split("", ...)`
succeeds.

```py
re.split("", s)
re.split(r"", s)

```

<!-- fmt:on -->

## Assigned patterns and replacements

<!-- fmt:off -->

A single assignment to a string pattern is followed.

```py

import re

pat1 = "needle"

# snapshot: unnecessary-regular-expression
re.sub(pat1, "", haystack)

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
 --> src/mdtest_snippet.py:7:1
  |
7 | re.sub(pat1, "", haystack)
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `haystack.replace(pat1, "")`
  |
6 | # snapshot: unnecessary-regular-expression
  - re.sub(pat1, "", haystack)
7 + haystack.replace(pat1, "")
8 |
  |
```

An alias introduced by an assignment expression is not followed.

```py
if pat4 := pat1:
    re.sub(pat4, "", haystack)

```

A single assignment to the replacement string is followed as well.

```py
repl = "new"
# snapshot: unnecessary-regular-expression
re.sub(r"abc", repl, haystack)

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:14:1
   |
14 | re.sub(r"abc", repl, haystack)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `haystack.replace(r"abc", repl)`
   |
13 | # snapshot: unnecessary-regular-expression
   - re.sub(r"abc", repl, haystack)
14 + haystack.replace(r"abc", repl)
   |
```

<!-- fmt:on -->

## Comparisons with None

<!-- fmt:off -->

A search compared with `None` becomes a negated membership test.

```py
import re

s = "str"

# snapshot: unnecessary-regular-expression
re.search("abc", s) is None

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
 --> src/mdtest_snippet.py:6:1
  |
6 | re.search("abc", s) is None
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"abc" not in s`
  |
5 | # snapshot: unnecessary-regular-expression
  - re.search("abc", s) is None
6 + "abc" not in s
7 |
  |
```

The opposite comparison becomes a positive membership test.

```py

# snapshot: unnecessary-regular-expression
re.search("abc", s) is not None

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:10:1
   |
10 | re.search("abc", s) is not None
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `"abc" in s`
   |
9  | # snapshot: unnecessary-regular-expression
   - re.search("abc", s) is not None
10 + "abc" in s
11 |
   |
```

A match compared with `None` becomes a negated `startswith` call.

```py

# snapshot: unnecessary-regular-expression
re.match("abc", s) is None

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:14:1
   |
14 | re.match("abc", s) is None
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `not s.startswith("abc")`
   |
13 | # snapshot: unnecessary-regular-expression
   - re.match("abc", s) is None
14 + not s.startswith("abc")
15 |
   |
```

The opposite comparison removes the negation.

```py

# snapshot: unnecessary-regular-expression
re.match("abc", s) is not None

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:18:1
   |
18 | re.match("abc", s) is not None
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `s.startswith("abc")`
   |
17 | # snapshot: unnecessary-regular-expression
   - re.match("abc", s) is not None
18 + s.startswith("abc")
19 |
   |
```

A full match compared with `None` becomes an inequality.

```py

# snapshot: unnecessary-regular-expression
re.fullmatch("abc", s) is None

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:22:1
   |
22 | re.fullmatch("abc", s) is None
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `s != "abc"`
   |
21 | # snapshot: unnecessary-regular-expression
   - re.fullmatch("abc", s) is None
22 + s != "abc"
23 |
   |
```

The opposite comparison becomes an equality.

```py

# snapshot: unnecessary-regular-expression
re.fullmatch("abc", s) is not None

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:26:1
   |
26 | re.fullmatch("abc", s) is not None
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `s == "abc"`
   |
25 | # snapshot: unnecessary-regular-expression
   - re.fullmatch("abc", s) is not None
26 + s == "abc"
27 |
   |
```

A comment inside the replaced comparison would be deleted, so the fix is unsafe.

```py

if (
    # snapshot: unnecessary-regular-expression
    re.fullmatch(
        "a really really really really long string",
        s,
    )
    # with a comment here
    is None
):
    pass


```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:31:5
   |
31 | /     re.fullmatch(
32 | |         "a really really really really long string",
33 | |         s,
34 | |     )
35 | |     # with a comment here
36 | |     is None
   | |___________^
help: Replace with `s != "a really really really really long string"`
   |
30 |     # snapshot: unnecessary-regular-expression
   -     re.fullmatch(
   -         "a really really really really long string",
   -         s,
   -     )
   -     # with a comment here
   -     is None
31 +     s != "a really really really really long string"
32 | ):
   |
note: This is an unsafe fix and may change runtime behavior
```

Comments outside the comparison are preserved and the fix remains safe.

```py
if (  # leading
    # snapshot: unnecessary-regular-expression
    re.fullmatch(
        "a really really really really long string",
        s,
    )
    is None  # trailing
):
    pass

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:43:5
   |
43 | /     re.fullmatch(
44 | |         "a really really really really long string",
45 | |         s,
46 | |     )
47 | |     is None  # trailing
   | |___________^
help: Replace with `s != "a really really really really long string"`
   |
42 |     # snapshot: unnecessary-regular-expression
   -     re.fullmatch(
   -         "a really really really really long string",
   -         s,
   -     )
   -     is None  # trailing
43 +     s != "a really really really really long string"  # trailing
44 | ):
   |
```

<!-- fmt:on -->

## Bytes patterns

<!-- fmt:off -->

Bytes patterns and replacements retain their raw-bytes spelling in the string-method fix.

```py
import re

b_src = b"abc"

# snapshot: unnecessary-regular-expression
re.sub(rb"x", b"y", b_src)

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
 --> src/mdtest_snippet.py:6:1
  |
6 | re.sub(rb"x", b"y", b_src)
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `b_src.replace(rb"x", b"y")`
  |
5 | # snapshot: unnecessary-regular-expression
  - re.sub(rb"x", b"y", b_src)
6 + b_src.replace(rb"x", b"y")
7 |
  |
```

A bytes match used as a condition becomes a `startswith` call.

```py
# snapshot: unnecessary-regular-expression
if re.match(rb"abc", b_src):
    pass

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
 --> src/mdtest_snippet.py:9:4
  |
9 | if re.match(rb"abc", b_src):
  |    ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `b_src.startswith(rb"abc")`
   |
8  | # snapshot: unnecessary-regular-expression
   - if re.match(rb"abc", b_src):
9  + if b_src.startswith(rb"abc"):
10 |     pass
   |
```

A bytes search used as a condition becomes a membership test.

```py
# snapshot: unnecessary-regular-expression
if re.search(rb"x", b_src):
    pass

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:13:4
   |
13 | if re.search(rb"x", b_src):
   |    ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `rb"x" in b_src`
   |
12 | # snapshot: unnecessary-regular-expression
   - if re.search(rb"x", b_src):
13 + if rb"x" in b_src:
14 |     pass
   |
```

A bytes split uses the corresponding method.

```py
# snapshot: unnecessary-regular-expression
re.split(rb"abc", b_src)

```

```snapshot
error[RUF055]: Plain string pattern passed to `re` function
  --> src/mdtest_snippet.py:17:1
   |
17 | re.split(rb"abc", b_src)
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `b_src.split(rb"abc")`
   |
16 | # snapshot: unnecessary-regular-expression
   - re.split(rb"abc", b_src)
17 + b_src.split(rb"abc")
18 |
   |
```

Metacharacters in bytes patterns prevent replacement.

```py
re.sub(rb"ab[c]", b"", b_src)
re.match(rb"ab[c]", b_src)
re.search(rb"ab[c]", b_src)
re.fullmatch(rb"ab[c]", b_src)
re.split(rb"ab[c]", b_src)

```

An empty bytes split pattern is accepted too.

```py
re.split(rb"", b_src)
```

<!-- fmt:on -->
