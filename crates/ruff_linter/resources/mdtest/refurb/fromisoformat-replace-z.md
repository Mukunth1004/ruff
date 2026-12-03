# `fromisoformat-replace-z` (`FURB162`)

```toml
target-version = "py315"
lint.select = ["FURB162"]
```

## Zero-offset replacements

On Python 3.11 and later, `datetime.fromisoformat` accepts a trailing `Z`. Replacing or stripping
it before adding a zero offset is unnecessary; every fix is unsafe because the original
transformation may also change other parts of the string.

<!-- fmt:off -->

```py
from datetime import datetime

date = ""


```

<!-- fmt:on -->

<!-- fmt:off -->

```py
# snapshot: fromisoformat-replace-z
datetime.fromisoformat(date.replace("Z", "+00:00"))
# snapshot: fromisoformat-replace-z
datetime.fromisoformat(date.replace("Z", "-00:" "00"))

```

```snapshot
error[FURB162]: Unnecessary timezone replacement with zero offset
 --> src/mdtest_snippet.py:7:24
  |
7 | datetime.fromisoformat(date.replace("Z", "+00:00"))
  |                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `.replace()` call
  |
6 | # snapshot: fromisoformat-replace-z
  - datetime.fromisoformat(date.replace("Z", "+00:00"))
7 + datetime.fromisoformat(date)
8 | # snapshot: fromisoformat-replace-z
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB162]: Unnecessary timezone replacement with zero offset
 --> src/mdtest_snippet.py:9:24
  |
9 | datetime.fromisoformat(date.replace("Z", "-00:" "00"))
  |                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `.replace()` call
   |
8  | # snapshot: fromisoformat-replace-z
   - datetime.fromisoformat(date.replace("Z", "-00:" "00"))
9  + datetime.fromisoformat(date)
10 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Removing the final character and appending an offset, or stripping `Z` and concatenating offset
literals, are recognized as well.

<!-- fmt:off -->

```py
# snapshot: fromisoformat-replace-z
datetime.fromisoformat(date[:-1] + "-00")
# snapshot: fromisoformat-replace-z
datetime.fromisoformat(date[:-1:] + "-0000")

# snapshot: fromisoformat-replace-z
datetime.fromisoformat(date.strip("Z") + """+0"""
                                         """0""")

```

```snapshot
error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:12:24
   |
12 | datetime.fromisoformat(date[:-1] + "-00")
   |                        ^^^^^^^^^^^^^^^^^
help: Remove `.replace()` call
   |
11 | # snapshot: fromisoformat-replace-z
   - datetime.fromisoformat(date[:-1] + "-00")
12 + datetime.fromisoformat(date)
13 | # snapshot: fromisoformat-replace-z
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:14:24
   |
14 | datetime.fromisoformat(date[:-1:] + "-0000")
   |                        ^^^^^^^^^^^^^^^^^^^^
help: Remove `.replace()` call
   |
13 | # snapshot: fromisoformat-replace-z
   - datetime.fromisoformat(date[:-1:] + "-0000")
14 + datetime.fromisoformat(date)
15 |
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:17:24
   |
17 |   datetime.fromisoformat(date.strip("Z") + """+0"""
   |  ________________________^
18 | |                                          """0""")
   | |________________________________________________^
help: Remove `.replace()` call
   |
16 | # snapshot: fromisoformat-replace-z
   - datetime.fromisoformat(date.strip("Z") + """+0"""
   -                                          """0""")
17 + datetime.fromisoformat(date)
18 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Parenthesized date expressions and surrounding comments are preserved where possible; comments
inside the removed operation are discarded.

<!-- fmt:off -->

```py
datetime.fromisoformat(
    # Preserved
    # snapshot: fromisoformat-replace-z
    (  # Preserved
        date
    ).replace("Z", "+00")
)

datetime.fromisoformat(
    # snapshot: fromisoformat-replace-z
    (date
     # Preserved
    )
      .
        rstrip("Z"
               # Unsafe
               ) + "-00" # Preserved
)

datetime.fromisoformat(
    # snapshot: fromisoformat-replace-z
    (  # Preserved
        date
    ).strip("Z") + "+0000"
)

datetime.fromisoformat(
    # snapshot: fromisoformat-replace-z
    (date
     # Preserved
    )
    [  # Unsafe
        :-1
    ] + "-00"
)

```

```snapshot
error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:23:5
   |
23 | /     (  # Preserved
24 | |         date
25 | |     ).replace("Z", "+00")
   | |_________________________^
help: Remove `.replace()` call
   |
24 |         date
   -     ).replace("Z", "+00")
25 +     )
26 | )
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:30:5
   |
30 | /     (date
31 | |      # Preserved
32 | |     )
33 | |       .
34 | |         rstrip("Z"
35 | |                # Unsafe
36 | |                ) + "-00" # Preserved
   | |________________________^
help: Remove `.replace()` call
   |
31 |      # Preserved
   -     )
   -       .
   -         rstrip("Z"
   -                # Unsafe
   -                ) + "-00" # Preserved
32 +     ) # Preserved
33 | )
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:41:5
   |
41 | /     (  # Preserved
42 | |         date
43 | |     ).strip("Z") + "+0000"
   | |__________________________^
help: Remove `.replace()` call
   |
42 |         date
   -     ).strip("Z") + "+0000"
43 +     )
44 | )
   |
note: This is an unsafe fix and may change runtime behavior


error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:48:5
   |
48 | /     (date
49 | |      # Preserved
50 | |     )
51 | |     [  # Unsafe
52 | |         :-1
53 | |     ] + "-00"
   | |_____________^
help: Remove `.replace()` call
   |
50 |     )
   -     [  # Unsafe
   -         :-1
   -     ] + "-00"
51 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

A leading `Z` illustrates why stripping before parsing is not always equivalent to passing the
original string.

<!-- fmt:off -->

```py
# snapshot: fromisoformat-replace-z
datetime.fromisoformat("Z2025-01-01T00:00:00Z".strip("Z") + "+00:00")

```

```snapshot
error[FURB162]: Unnecessary timezone replacement with zero offset
  --> src/mdtest_snippet.py:57:24
   |
57 | datetime.fromisoformat("Z2025-01-01T00:00:00Z".strip("Z") + "+00:00")
   |                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove `.replace()` call
   |
56 | # snapshot: fromisoformat-replace-z
   - datetime.fromisoformat("Z2025-01-01T00:00:00Z".strip("Z") + "+00:00")
57 + datetime.fromisoformat("Z2025-01-01T00:00:00Z")
58 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Other argument forms, offsets, operations, or slices are left unchanged.

<!-- fmt:off -->

```py
datetime.fromisoformat(date.replace("Z"))
datetime.fromisoformat(date.replace("Z", "+0000"), foo)
datetime.fromisoformat(date.replace("Z", "-0000"), foo = " bar")

datetime.fromisoformat(date.replace("Z", "-00", lorem = ipsum))
datetime.fromisoformat(date.replace("Z", -0000))

datetime.fromisoformat(date.replace("z", "+00"))
datetime.fromisoformat(date.replace("Z", "0000"))

datetime.fromisoformat(date.replace("Z", "-000"))

datetime.fromisoformat(date.rstrip("Z") + f"-00")
datetime.fromisoformat(date[:-1] + "-00" + '00')

datetime.fromisoformat(date[:-1] * "-00"'00')

datetime.fromisoformat(date[-1:] + "+00")
datetime.fromisoformat(date[-1::1] + "+00")

```

<!-- fmt:on -->

Escape sequences in the offset literal are decoded when testing whether it denotes a zero offset.

<!-- fmt:off -->

```py
# error: [fromisoformat-replace-z] "Unnecessary timezone replacement with zero offset"
datetime.fromisoformat(date.rstrip("Z") + "+\x30\60" '\u0030\N{DIGIT ZERO}')

```

<!-- fmt:on -->
