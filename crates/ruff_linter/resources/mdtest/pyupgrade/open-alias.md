# `open-alias` (`UP020`)

```toml
target-version = "py315"
lint.select = ["UP020"]
```

## The builtin open function

<!-- fmt:off -->

The `io.open` alias can be replaced with the builtin `open` without changing the call arguments.

```py
import io

# snapshot: open-alias
with io.open("f.txt", mode="r", buffering=-1, **kwargs) as f:
    print(f.read())

```

```snapshot
error[UP020]: Use builtin `open`
 --> src/mdtest_snippet.py:4:6
  |
4 | with io.open("f.txt", mode="r", buffering=-1, **kwargs) as f:
  |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with builtin `open`
  |
3 | # snapshot: open-alias
  - with io.open("f.txt", mode="r", buffering=-1, **kwargs) as f:
4 + with open("f.txt", mode="r", buffering=-1, **kwargs) as f:
5 |     print(f.read())
  |
```

A directly imported `io.open` shadows the builtin name, so the fix imports `builtins` and calls `builtins.open`.

```py
from io import open

# snapshot: open-alias
with open("f.txt") as f:
    print(f.read())


```

```snapshot
error[UP020]: Use builtin `open`
  --> src/mdtest_snippet.py:10:6
   |
10 | with open("f.txt") as f:
   |      ^^^^^^^^^^^^^
help: Replace with builtin `open`
   |
7  | from io import open
8  + import builtins
9  |
10 | # snapshot: open-alias
   - with open("f.txt") as f:
11 + with builtins.open("f.txt") as f:
12 |     print(f.read())
   |
```

If comments separate the receiver from `.open`, the fix removes those comments and is unsafe.

```py
with (
    # snapshot: open-alias
    io  # text
    # text
    .open("file.txt") as f
):
    ...

```

```snapshot
error[UP020]: Use builtin `open`
  --> src/mdtest_snippet.py:16:5
   |
16 | /     io  # text
17 | |     # text
18 | |     .open("file.txt") as f
   | |_____________________^
help: Replace with builtin `open`
   |
7  | from io import open
8  + import builtins
9  |
--------------------------------------------------------------------------------
16 |     # snapshot: open-alias
   -     io  # text
   -     # text
   -     .open("file.txt") as f
17 +     builtins.open("file.txt") as f
18 | ):
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
