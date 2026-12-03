# `import-outside-top-level` (`PLC0415`)

```toml
target-version = "py315"
lint.select = ["PLC0415"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Import statement scope

<!-- fmt:off -->

Imports nested in a module-level conditional are still considered top-level, including a
`TYPE_CHECKING` block.

```py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import string


```

Ruff reports imports inside functions, including a statement importing multiple modules.

```py
def import_in_function():
    # snapshot: import-outside-top-level
    import symtable
    # snapshot: import-outside-top-level
    import os, sys
```

```snapshot
error[PLC0415]: `import` should be at the top-level of a file
 --> src/mdtest_snippet.py:9:5
  |
9 |     import symtable
  |     ^^^^^^^^^^^^^^^


error[PLC0415]: `import` should be at the top-level of a file
  --> src/mdtest_snippet.py:11:5
   |
11 |     import os, sys
   |     ^^^^^^^^^^^^^^
```

Aliased module imports are reported too.

```py
    # snapshot: import-outside-top-level
    import time as thyme
    # snapshot: import-outside-top-level
    import random as rand, socket as sock
```

```snapshot
error[PLC0415]: `import` should be at the top-level of a file
  --> src/mdtest_snippet.py:13:5
   |
13 |     import time as thyme
   |     ^^^^^^^^^^^^^^^^^^^^


error[PLC0415]: `import` should be at the top-level of a file
  --> src/mdtest_snippet.py:15:5
   |
15 |     import random as rand, socket as sock
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

The same check applies to `from` imports with or without aliases.

```py
    # snapshot: import-outside-top-level
    from collections import defaultdict
    # snapshot: import-outside-top-level
    from math import sin as sign, cos as cosplay

```

```snapshot
error[PLC0415]: `import` should be at the top-level of a file
  --> src/mdtest_snippet.py:17:5
   |
17 |     from collections import defaultdict
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


error[PLC0415]: `import` should be at the top-level of a file
  --> src/mdtest_snippet.py:19:5
   |
19 |     from math import sin as sign, cos as cosplay
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

Imports inside class bodies or methods are also reported.

```py

class ClassWithImports:
    # snapshot: import-outside-top-level
    import tokenize

    def __init__(self):
        # snapshot: import-outside-top-level
        import trace

```

```snapshot
error[PLC0415]: `import` should be at the top-level of a file
  --> src/mdtest_snippet.py:24:5
   |
24 |     import tokenize
   |     ^^^^^^^^^^^^^^^


error[PLC0415]: `import` should be at the top-level of a file
  --> src/mdtest_snippet.py:28:9
   |
28 |         import trace
   |         ^^^^^^^^^^^^
```

<!-- fmt:on -->
