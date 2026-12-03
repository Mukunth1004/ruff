# `deprecated-mock-import` (`UP026`)

```toml
target-version = "py315"

[lint]
select = ["UP026"]
```

## Only the original module listed

When `unittest` is absent from `__lazy_modules__`, the replacement would make the import eager, so
the diagnostic has no fix.

```py
__lazy_modules__ = ["mock"]
import mock  # snapshot: deprecated-mock-import
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
 --> src/mdtest_snippet.py:2:8
  |
2 | import mock  # snapshot: deprecated-mock-import
  |        ^^^^
help: Import from `unittest.mock` instead
```

## Splitting an import with one replacement module listed

Listing `unittest` preserves laziness for `mock`, but the fix would make `patch` eager because
`unittest.mock` is not listed. The diagnostic has no fix.

```py
__lazy_modules__ = ["mock", "unittest"]
from mock import mock, patch  # snapshot: deprecated-mock-import
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
 --> src/mdtest_snippet.py:2:1
  |
2 | from mock import mock, patch  # snapshot: deprecated-mock-import
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
```

## Explicit lazy imports

The replacement imports retain `lazy`, including when a `from` import is split.

```py
lazy from mock import mock, patch  # snapshot: deprecated-mock-import
lazy import mock  # snapshot: deprecated-mock-import
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
 --> src/mdtest_snippet.py:1:1
  |
1 | lazy from mock import mock, patch  # snapshot: deprecated-mock-import
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
  |
  - lazy from mock import mock, patch  # snapshot: deprecated-mock-import
1 + lazy from unittest.mock import patch
2 + lazy from unittest import mock  # snapshot: deprecated-mock-import
3 | lazy import mock  # snapshot: deprecated-mock-import
  |


error[UP026]: `mock` is deprecated, use `unittest.mock`
 --> src/mdtest_snippet.py:2:13
  |
2 | lazy import mock  # snapshot: deprecated-mock-import
  |             ^^^^
help: Import from `unittest.mock` instead
  |
1 | lazy from mock import mock, patch  # snapshot: deprecated-mock-import
  - lazy import mock  # snapshot: deprecated-mock-import
2 + lazy from unittest import mock  # snapshot: deprecated-mock-import
  |
```

## Eager imports and attribute access

<!-- fmt:off -->

The safe fix replaces eager imports of the third-party `mock` package with imports from `unittest.mock`.

```py
if True:
    # snapshot: deprecated-mock-import
    import mock
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
 --> src/mdtest_snippet.py:3:12
  |
3 |     import mock
  |            ^^^^
help: Import from `unittest.mock` instead
  |
2 |     # snapshot: deprecated-mock-import
  -     import mock
3 +     from unittest import mock
4 |
  |
```

When an import also contains another module, that module remains in its own import statement.

```py

if True:
    # snapshot: deprecated-mock-import
    import mock, sys
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
 --> src/mdtest_snippet.py:7:12
  |
7 |     import mock, sys
  |            ^^^^
help: Import from `unittest.mock` instead
  |
6 |     # snapshot: deprecated-mock-import
  -     import mock, sys
7 +     import sys
8 +     from unittest import mock
9 |
  |
```

Wildcard and dotted imports are rewritten to their corresponding standard-library form.

```py

if True:
    # snapshot: deprecated-mock-import
    from mock import *
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:11:5
   |
11 |     from mock import *
   |     ^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
10 |     # snapshot: deprecated-mock-import
   -     from mock import *
11 +     from unittest.mock import *
12 |
   |
```

```py

# snapshot: deprecated-mock-import
import mock.mock
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:14:8
   |
14 | import mock.mock
   |        ^^^^^^^^^
help: Import from `unittest.mock` instead
   |
13 | # snapshot: deprecated-mock-import
   - import mock.mock
14 + from unittest import mock
15 |
   |
```

Other modules and following source statements are preserved.

```py

# snapshot: deprecated-mock-import
import contextlib, mock, sys
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:17:20
   |
17 | import contextlib, mock, sys
   |                    ^^^^
help: Import from `unittest.mock` instead
   |
16 | # snapshot: deprecated-mock-import
   - import contextlib, mock, sys
17 + import contextlib, sys
18 + from unittest import mock
19 |
   |
```

```py

# snapshot: deprecated-mock-import
import mock, sys
x = "This code should be preserved one line below the mock"
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:20:8
   |
20 | import mock, sys
   |        ^^^^
help: Import from `unittest.mock` instead
   |
19 | # snapshot: deprecated-mock-import
   - import mock, sys
20 + import sys
21 + from unittest import mock
22 | x = "This code should be preserved one line below the mock"
   |
```

Importing `mock` from the package becomes an import from `unittest`.

```py

# snapshot: deprecated-mock-import
from mock import mock
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:24:1
   |
24 | from mock import mock
   | ^^^^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
23 | # snapshot: deprecated-mock-import
   - from mock import mock
24 + from unittest import mock
25 |
   |
```

When other members share the import, they remain imported from `unittest.mock`. A trailing comma
is preserved.

```py

# snapshot: deprecated-mock-import
from mock import (
    mock,
    a,
    b,
    c,
)
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:27:1
   |
27 | / from mock import (
28 | |     mock,
29 | |     a,
30 | |     b,
31 | |     c,
32 | | )
   | |_^
help: Import from `unittest.mock` instead
   |
26 | # snapshot: deprecated-mock-import
   - from mock import (
   -     mock,
27 + from unittest.mock import (
28 |     a,
29 |     b,
30 |     c,
31 | )
32 + from unittest import mock
33 | # snapshot: deprecated-mock-import
   |
```

```py
# snapshot: deprecated-mock-import
from mock import (
    a,
    b,
    c,
    mock,
)
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:34:1
   |
34 | / from mock import (
35 | |     a,
36 | |     b,
37 | |     c,
38 | |     mock,
39 | | )
   | |_^
help: Import from `unittest.mock` instead
   |
33 | # snapshot: deprecated-mock-import
   - from mock import (
34 + from unittest.mock import (
35 |     a,
36 |     b,
37 |     c,
   -     mock,
38 | )
39 + from unittest import mock
40 |
   |
```

An import without a trailing comma remains without one after removing `mock`.

```py

# snapshot: deprecated-mock-import
from mock import (
    mock,
    a,
    b,
    c
)
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:42:1
   |
42 | / from mock import (
43 | |     mock,
44 | |     a,
45 | |     b,
46 | |     c
47 | | )
   | |_^
help: Import from `unittest.mock` instead
   |
41 | # snapshot: deprecated-mock-import
   - from mock import (
   -     mock,
42 + from unittest.mock import (
43 |     a,
44 |     b,
45 |     c
46 | )
47 + from unittest import mock
48 | # snapshot: deprecated-mock-import
   |
```

```py
# snapshot: deprecated-mock-import
from mock import (
    a,
    b,
    c,
    mock
)
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:49:1
   |
49 | / from mock import (
50 | |     a,
51 | |     b,
52 | |     c,
53 | |     mock
54 | | )
   | |_^
help: Import from `unittest.mock` instead
   |
48 | # snapshot: deprecated-mock-import
   - from mock import (
49 + from unittest.mock import (
50 |     a,
51 |     b,
   -     c,
   -     mock
52 +     c
53 | )
54 + from unittest import mock
55 | # snapshot: deprecated-mock-import
   |
```

```py
# snapshot: deprecated-mock-import
from mock import mock, a, b, c
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:56:1
   |
56 | from mock import mock, a, b, c
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
55 | # snapshot: deprecated-mock-import
   - from mock import mock, a, b, c
56 + from unittest.mock import a, b, c
57 + from unittest import mock
58 | # snapshot: deprecated-mock-import
   |
```

```py
# snapshot: deprecated-mock-import
from mock import a, b, c, mock

```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:58:1
   |
58 | from mock import a, b, c, mock
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
57 | # snapshot: deprecated-mock-import
   - from mock import a, b, c, mock
58 + from unittest.mock import a, b, c
59 + from unittest import mock
60 |
   |
```

Indented imports receive the same member split.

```py
if True:
    if False:
        # snapshot: deprecated-mock-import
        from mock import (
            mock,
            a,
            b,
            c
        )
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:63:9
   |
63 | /         from mock import (
64 | |             mock,
65 | |             a,
66 | |             b,
67 | |             c
68 | |         )
   | |_________^
help: Import from `unittest.mock` instead
   |
62 |         # snapshot: deprecated-mock-import
   -         from mock import (
   -             mock,
63 +         from unittest.mock import (
64 |             a,
65 |             b,
66 |             c
67 |         )
68 +         from unittest import mock
69 |
   |
```

An unrelated import is accepted. Repeated imports of `mock` each receive a diagnostic for the same
rewritten statement.

```py

# OK
import os, io

# snapshot: deprecated-mock-import
# error: 14 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
import mock, mock
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:75:8
   |
75 | import mock, mock
   |        ^^^^
help: Import from `unittest.mock` instead
   |
74 | # error: 14 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
   - import mock, mock
75 + from unittest import mock
76 + from unittest import mock
77 |
   |
```

Import aliases are preserved.

```py

# snapshot: deprecated-mock-import
import mock as foo
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:78:8
   |
78 | import mock as foo
   |        ^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
77 | # snapshot: deprecated-mock-import
   - import mock as foo
78 + from unittest import mock as foo
79 |
   |
```

```py

# snapshot: deprecated-mock-import
from mock import mock as foo
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:81:1
   |
81 | from mock import mock as foo
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
80 | # snapshot: deprecated-mock-import
   - from mock import mock as foo
81 + from unittest import mock as foo
82 |
   |
```

Multiple aliases are emitted as separate imports, and unrelated modules remain in place.

```py

if True:
    # snapshot: deprecated-mock-import
    # error: 25 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
    # error: 38 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
    import mock as foo, mock as bar, mock
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:87:12
   |
87 |     import mock as foo, mock as bar, mock
   |            ^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
86 |     # error: 38 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
   -     import mock as foo, mock as bar, mock
87 +     from unittest import mock as foo
88 +     from unittest import mock as bar
89 +     from unittest import mock
90 |
   |
```

```py

    # snapshot: deprecated-mock-import
    # error: 25 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
    # error: 38 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
    import mock as foo, mock as bar, mock, os
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:92:12
   |
92 |     import mock as foo, mock as bar, mock, os
   |            ^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
91 |     # error: 38 [deprecated-mock-import] "`mock` is deprecated, use `unittest.mock`"
   -     import mock as foo, mock as bar, mock, os
92 +     import os
93 +     from unittest import mock as foo
94 +     from unittest import mock as bar
95 +     from unittest import mock
96 |
   |
```

```py

if True:
    # snapshot: deprecated-mock-import
    from mock import mock as foo, mock as bar, mock
```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
  --> src/mdtest_snippet.py:96:5
   |
96 |     from mock import mock as foo, mock as bar, mock
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Import from `unittest.mock` instead
   |
95 |     # snapshot: deprecated-mock-import
   -     from mock import mock as foo, mock as bar, mock
96 +     from unittest import mock as foo
97 +     from unittest import mock as bar
98 +     from unittest import mock
99 |
   |
```

The public `mock.Mock()` access is accepted; a redundant `mock.mock.Mock()` access is simplified.

```py


# OK.
x = mock.Mock()

# snapshot: deprecated-mock-import
x = mock.mock.Mock()

```

```snapshot
error[UP026]: `mock` is deprecated, use `unittest.mock`
   --> src/mdtest_snippet.py:103:5
    |
103 | x = mock.mock.Mock()
    |     ^^^^^^^^^
help: Replace `mock.mock` with `mock`
    |
102 | # snapshot: deprecated-mock-import
    - x = mock.mock.Mock()
103 + x = mock.Mock()
    |
```

<!-- fmt:on -->
