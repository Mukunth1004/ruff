# `os-listdir` (`PTH208`)

```toml
target-version = "py315"
lint.select = ["PTH208"]
```

## Directory listings

`os.listdir` can be expressed with `Path.iterdir`, but the suggestion requires manual review because
it changes the result from a list to an iterator.

```py
# fmt: off
import os

# snapshot: os-listdir
os.listdir('.')
# fmt: on
```

```snapshot
error[PTH208]: Use `pathlib.Path.iterdir()` instead.
 --> src/mdtest_snippet.py:5:1
  |
5 | os.listdir('.')
  | ^^^^^^^^^^
help: Replace with `Path(...).iterdir()`
  |
2 | import os
3 + import pathlib
4 |
5 | # snapshot: os-listdir
  - os.listdir('.')
6 + pathlib.Path('.').iterdir()
7 | # fmt: on
  |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

A bytes argument is also reported, even though the suggested `Path` construction may be invalid.

```py
# fmt: off
# snapshot: os-listdir
os.listdir(b'.')
# fmt: on
```

```snapshot
error[PTH208]: Use `pathlib.Path.iterdir()` instead.
 --> src/mdtest_snippet.py:9:1
  |
9 | os.listdir(b'.')
  | ^^^^^^^^^^
help: Replace with `Path(...).iterdir()`
   |
2  | import os
3  + import pathlib
4  |
--------------------------------------------------------------------------------
9  | # snapshot: os-listdir
   - os.listdir(b'.')
10 + pathlib.Path(b'.').iterdir()
11 | # fmt: on
   |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

The same suggestion is offered for a string stored in a variable.

```py
# fmt: off
string_path = '.'

# snapshot: os-listdir
os.listdir(string_path)
# fmt: on
```

```snapshot
error[PTH208]: Use `pathlib.Path.iterdir()` instead.
  --> src/mdtest_snippet.py:15:1
   |
15 | os.listdir(string_path)
   | ^^^^^^^^^^
help: Replace with `Path(...).iterdir()`
   |
2  | import os
3  + import pathlib
4  |
--------------------------------------------------------------------------------
15 | # snapshot: os-listdir
   - os.listdir(string_path)
16 + pathlib.Path(string_path).iterdir()
17 | # fmt: on
   |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

A bytes-valued variable is reported as well.

```py
# fmt: off
bytes_path = b'.'

# snapshot: os-listdir
os.listdir(bytes_path)
# fmt: on
```

```snapshot
error[PTH208]: Use `pathlib.Path.iterdir()` instead.
  --> src/mdtest_snippet.py:21:1
   |
21 | os.listdir(bytes_path)
   | ^^^^^^^^^^
help: Replace with `Path(...).iterdir()`
   |
2  | import os
3  + import pathlib
4  |
--------------------------------------------------------------------------------
21 | # snapshot: os-listdir
   - os.listdir(bytes_path)
22 + pathlib.Path(bytes_path).iterdir()
23 | # fmt: on
   |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

When `Path` has already been imported, the suggestion reuses it.

```py
# fmt: off
from pathlib import Path

path_path = Path('.')

# snapshot: os-listdir
os.listdir(path_path)
# fmt: on
```

```snapshot
error[PTH208]: Use `pathlib.Path.iterdir()` instead.
  --> src/mdtest_snippet.py:29:1
   |
29 | os.listdir(path_path)
   | ^^^^^^^^^^
help: Replace with `Path(...).iterdir()`
   |
28 | # snapshot: os-listdir
   - os.listdir(path_path)
29 + Path(path_path).iterdir()
30 | # fmt: on
   |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

A listing used as a condition still receives the manual-review suggestion.

```py
# fmt: off
# snapshot: os-listdir
if os.listdir("dir"):
    ...
# fmt: on
```

```snapshot
error[PTH208]: Use `pathlib.Path.iterdir()` instead.
  --> src/mdtest_snippet.py:33:4
   |
33 | if os.listdir("dir"):
   |    ^^^^^^^^^^
help: Replace with `Path(...).iterdir()`
   |
32 | # snapshot: os-listdir
   - if os.listdir("dir"):
33 + if Path("dir").iterdir():
34 |     ...
   |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

The membership-test context is reported too.

```py
# fmt: off
# snapshot: os-listdir
if "file" in os.listdir("dir"):
    ...
# fmt: on
```

```snapshot
error[PTH208]: Use `pathlib.Path.iterdir()` instead.
  --> src/mdtest_snippet.py:38:14
   |
38 | if "file" in os.listdir("dir"):
   |              ^^^^^^^^^^
help: Replace with `Path(...).iterdir()`
   |
37 | # snapshot: os-listdir
   - if "file" in os.listdir("dir"):
38 + if "file" in Path("dir").iterdir():
39 |     ...
   |
note: This suggestion may be incorrect or produce invalid syntax. It requires manual review and cannot be applied automatically
```

File-descriptor arguments are accepted.

```py
os.listdir(1)

os.listdir(path=1)

```
