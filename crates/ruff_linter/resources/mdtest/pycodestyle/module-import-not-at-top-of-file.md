# `module-import-not-at-top-of-file` (`E402`)

```toml
target-version = "py315"
lint.select = ["E402"]
lint.preview = true
```

## Import after a module docstring

In preview, the unsafe fix moves a late import just after the module docstring.

```py
"""module docstring"""

print("something")

# snapshot: module-import-not-at-top-of-file
import os

```

```snapshot
error[E402]: Module level import not at top of file
 --> src/mdtest_snippet.py:6:1
  |
6 | import os
  | ^^^^^^^^^
help: Move module level imports to top of file
  |
1 | """module docstring"""
2 + import os
3 |
4 | print("something")
5 |
6 | # snapshot: module-import-not-at-top-of-file
  - import os
  |
note: This is an unsafe fix and may change runtime behavior
```

## Import after a future import

A late ordinary import is moved after the existing future import.

<!-- fmt:off -->

```py
from __future__ import annotations

print("something")

# snapshot: module-import-not-at-top-of-file
import os

```

```snapshot
error[E402]: Module level import not at top of file
 --> src/mdtest_snippet.py:6:1
  |
6 | import os
  | ^^^^^^^^^
help: Move module level imports to top of file
  |
1 | from __future__ import annotations
2 + import os
3 |
4 | print("something")
5 |
6 | # snapshot: module-import-not-at-top-of-file
  - import os
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Import after a shebang

A shebang remains the first physical line when the late import is moved.

<!-- fmt:off -->

```py
#!/usr/bin/python3

print("something")

# snapshot: module-import-not-at-top-of-file
import os

```

```snapshot
error[E402]: Module level import not at top of file
 --> src/mdtest_snippet.py:6:1
  |
6 | import os
  | ^^^^^^^^^
help: Move module level imports to top of file
  |
2 |
3 + import os
4 | print("something")
5 |
6 | # snapshot: module-import-not-at-top-of-file
  - import os
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Shebang, docstring, and future import

With all three present, the import is inserted after the future import.

<!-- fmt:off -->

```py
#!/usr/bin/python3

"""docstring"""

from __future__ import annotations

print("something")

# snapshot: module-import-not-at-top-of-file
import os

```

```snapshot
error[E402]: Module level import not at top of file
  --> src/mdtest_snippet.py:10:1
   |
10 | import os
   | ^^^^^^^^^
help: Move module level imports to top of file
   |
5  | from __future__ import annotations
6  + import os
7  |
8  | print("something")
9  |
10 | # snapshot: module-import-not-at-top-of-file
   - import os
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Comments on moved imports

The fix moves each late import ahead of executable code while retaining comments attached to
the import or its parenthesized members.

<!-- fmt:off -->

```py
import os

print("something")

```

The ordinary late import is moved before the existing import.

```py
# snapshot: module-import-not-at-top-of-file
import last

```

```snapshot
error[E402]: Module level import not at top of file
 --> src/mdtest_snippet.py:6:1
  |
6 | import last
  | ^^^^^^^^^^^
help: Move module level imports to top of file
  |
1 + import last
2 | import os
--------------------------------------------------------------------------------
6 | # snapshot: module-import-not-at-top-of-file
  - import last
7 |
  |
note: This is an unsafe fix and may change runtime behavior
```

An inline comment moves with its import.

```py
# snapshot: module-import-not-at-top-of-file
import late  # comment-late

```

```snapshot
error[E402]: Module level import not at top of file
 --> src/mdtest_snippet.py:9:1
  |
9 | import late  # comment-late
  | ^^^^^^^^^^^
help: Move module level imports to top of file
   |
1  + import late  # comment-late
2  | import os
--------------------------------------------------------------------------------
9  | # snapshot: module-import-not-at-top-of-file
   - import late  # comment-late
10 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A comment on the opening parenthesis stays attached.

```py
# snapshot: module-import-not-at-top-of-file
from late_paren1 import (  # comment-late_paren1
    value
)

```

```snapshot
error[E402]: Module level import not at top of file
  --> src/mdtest_snippet.py:12:1
   |
12 | / from late_paren1 import (  # comment-late_paren1
13 | |     value
14 | | )
   | |_^
help: Move module level imports to top of file
   |
1  + from late_paren1 import (  # comment-late_paren1
2  +     value
3  + )
4  | import os
--------------------------------------------------------------------------------
14 | # snapshot: module-import-not-at-top-of-file
   - from late_paren1 import (  # comment-late_paren1
   -     value
   - )
15 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A comment on an imported member is preserved.

```py
# snapshot: module-import-not-at-top-of-file
from late_paren2 import (
    value  # comment-late_paren2
)

```

```snapshot
error[E402]: Module level import not at top of file
  --> src/mdtest_snippet.py:17:1
   |
17 | / from late_paren2 import (
18 | |     value  # comment-late_paren2
19 | | )
   | |_^
help: Move module level imports to top of file
   |
1  + from late_paren2 import (
2  +     value  # comment-late_paren2
3  + )
4  | import os
--------------------------------------------------------------------------------
19 | # snapshot: module-import-not-at-top-of-file
   - from late_paren2 import (
   -     value  # comment-late_paren2
   - )
20 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A comment on the closing parenthesis is preserved.

```py
# snapshot: module-import-not-at-top-of-file
from late_paren3 import (
    value
)  # comment-late_paren3

```

```snapshot
error[E402]: Module level import not at top of file
  --> src/mdtest_snippet.py:22:1
   |
22 | / from late_paren3 import (
23 | |     value
24 | | )  # comment-late_paren3
   | |_^
help: Move module level imports to top of file
   |
1  + from late_paren3 import (
2  +     value
3  + )  # comment-late_paren3
4  | import os
--------------------------------------------------------------------------------
24 | # snapshot: module-import-not-at-top-of-file
   - from late_paren3 import (
   -     value
   - )  # comment-late_paren3
25 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Comments on individual members also move with a multiline import.

```py
# snapshot: module-import-not-at-top-of-file
from late_paren4 import (
    value1,
    value2,  # comment-late_paren4
    value3,
)

```

```snapshot
error[E402]: Module level import not at top of file
  --> src/mdtest_snippet.py:27:1
   |
27 | / from late_paren4 import (
28 | |     value1,
29 | |     value2,  # comment-late_paren4
30 | |     value3,
31 | | )
   | |_^
help: Move module level imports to top of file
   |
1  + from late_paren4 import (
2  +     value1,
3  +     value2,  # comment-late_paren4
4  +     value3,
5  + )
6  | import os
--------------------------------------------------------------------------------
31 | # snapshot: module-import-not-at-top-of-file
   - from late_paren4 import (
   -     value1,
   -     value2,  # comment-late_paren4
   -     value3,
   - )
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
