# `non-octal-permissions` (`RUF064`)

## Parent directory permissions

```toml
target-version = "py315"
lint.select = ["RUF064"]
```

The `mode` and `parent_mode` arguments to `os.makedirs` are checked independently.

```py
import os
from pathlib import Path

os.makedirs(
    "a/b",
    mode=700,  # error: [non-octal-permissions] "Non-octal mode"
    parent_mode=755,  # error: [non-octal-permissions] "Non-octal mode"
)
```

`Path.mkdir` also checks `parent_mode`, even when `mode` is omitted, and offers the same octal fix.

```py
Path("a/b").mkdir(parents=True, parent_mode=755)  # snapshot: non-octal-permissions
```

```snapshot
error[RUF064]: Non-octal mode
 --> src/mdtest_snippet.py:9:45
  |
9 | Path("a/b").mkdir(parents=True, parent_mode=755)  # snapshot: non-octal-permissions
  |                                             ^^^
info: Current value of 755 (0o1363) sets permissions: u=-wx, g=rw-, o=-wx
info: Suggested value of 0o755 sets permissions: u=rwx, g=r-x, o=r-x
help: Replace with octal literal
  |
8 | )
  - Path("a/b").mkdir(parents=True, parent_mode=755)  # snapshot: non-octal-permissions
9 + Path("a/b").mkdir(parents=True, parent_mode=0o755)  # snapshot: non-octal-permissions
  |
note: This is an unsafe fix and may change runtime behavior
```

## Supported permission modes

```toml
target-version = "py315"
lint.select = ["RUF064"]
```

<!-- fmt:off -->

For a decimal permission mode, Ruff displays the current permissions and suggests an unsafe
octal replacement when a common mode is recognized. Larger unsupported values are reported
without a fix.

```py
import dbm.gnu
import dbm.ndbm
import os
from pathlib import Path

# snapshot: non-octal-permissions
os.chmod("foo", 444)  # Error
os.chmod("foo", 0o444)  # OK
# snapshot: non-octal-permissions
os.chmod("foo", 7777)  # Error
# snapshot: non-octal-permissions
os.chmod("foo", 10000)  # Error
# snapshot: non-octal-permissions
os.chmod("foo", 99999)  # Error
```

```snapshot
error[RUF064]: Non-octal mode
 --> src/mdtest_snippet.py:7:17
  |
7 | os.chmod("foo", 444)  # Error
  |                 ^^^
info: Current value of 444 (0o674) sets permissions: u=rw-, g=rwx, o=r--
info: Suggested value of 0o444 sets permissions: u=r--, g=r--, o=r--
help: Replace with octal literal
  |
6 | # snapshot: non-octal-permissions
  - os.chmod("foo", 444)  # Error
7 + os.chmod("foo", 0o444)  # Error
8 | os.chmod("foo", 0o444)  # OK
  |
note: This is an unsafe fix and may change runtime behavior


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:10:17
   |
10 | os.chmod("foo", 7777)  # Error
   |                 ^^^^
info: Current value of 7777 (0o7141) sets permissions: u=--x, g=r--, o=--x
help: Replace with octal literal


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:12:17
   |
12 | os.chmod("foo", 10000)  # Error
   |                 ^^^^^
info: Current value of 10000 (0o3420) sets permissions: u=r--, g=-w-, o=---
help: Replace with octal literal


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:14:17
   |
14 | os.chmod("foo", 99999)  # Error
   |                 ^^^^^
help: Replace with octal literal
```

The mode argument is recognized in `os.umask` and `os.fchmod` as well.

```py

# snapshot: non-octal-permissions
os.umask(777)  # Error
os.umask(0o777)  # OK

# snapshot: non-octal-permissions
os.fchmod(0, 400)  # Error
os.fchmod(0, 0o400)  # OK
```

```snapshot
error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:17:10
   |
17 | os.umask(777)  # Error
   |          ^^^
info: Current value of 777 (0o1411) sets permissions: u=r--, g=--x, o=--x
info: Suggested value of 0o777 sets permissions: u=rwx, g=rwx, o=rwx
help: Replace with octal literal
   |
16 | # snapshot: non-octal-permissions
   - os.umask(777)  # Error
17 + os.umask(0o777)  # Error
18 | os.umask(0o777)  # OK
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:21:14
   |
21 | os.fchmod(0, 400)  # Error
   |              ^^^
info: Current value of 400 (0o620) sets permissions: u=rw-, g=-w-, o=---
info: Suggested value of 0o400 sets permissions: u=r--, g=---, o=---
help: Replace with octal literal
   |
20 | # snapshot: non-octal-permissions
   - os.fchmod(0, 400)  # Error
21 + os.fchmod(0, 0o400)  # Error
22 | os.fchmod(0, 0o400)  # OK
   |
note: This is an unsafe fix and may change runtime behavior
```

The same check applies to `os.lchmod`, `os.mkdir`, and `os.makedirs`.

```py

# snapshot: non-octal-permissions
os.lchmod("foo", 755)  # Error
os.lchmod("foo", 0o755)  # OK

# snapshot: non-octal-permissions
os.mkdir("foo", 600)  # Error
os.mkdir("foo", 0o600)  # OK

# snapshot: non-octal-permissions
os.makedirs("foo", 644)  # Error
os.makedirs("foo", 0o644)  # OK
```

```snapshot
error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:25:18
   |
25 | os.lchmod("foo", 755)  # Error
   |                  ^^^
info: Current value of 755 (0o1363) sets permissions: u=-wx, g=rw-, o=-wx
info: Suggested value of 0o755 sets permissions: u=rwx, g=r-x, o=r-x
help: Replace with octal literal
   |
24 | # snapshot: non-octal-permissions
   - os.lchmod("foo", 755)  # Error
25 + os.lchmod("foo", 0o755)  # Error
26 | os.lchmod("foo", 0o755)  # OK
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:29:17
   |
29 | os.mkdir("foo", 600)  # Error
   |                 ^^^
info: Current value of 600 (0o1130) sets permissions: u=--x, g=-wx, o=---
info: Suggested value of 0o600 sets permissions: u=rw-, g=---, o=---
help: Replace with octal literal
   |
28 | # snapshot: non-octal-permissions
   - os.mkdir("foo", 600)  # Error
29 + os.mkdir("foo", 0o600)  # Error
30 | os.mkdir("foo", 0o600)  # OK
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:33:20
   |
33 | os.makedirs("foo", 644)  # Error
   |                    ^^^
info: Current value of 644 (0o1204) sets permissions: u=-w-, g=---, o=r--
info: Suggested value of 0o644 sets permissions: u=rw-, g=r--, o=r--
help: Replace with octal literal
   |
32 | # snapshot: non-octal-permissions
   - os.makedirs("foo", 644)  # Error
33 + os.makedirs("foo", 0o644)  # Error
34 | os.makedirs("foo", 0o644)  # OK
   |
note: This is an unsafe fix and may change runtime behavior
```

The mode passed to `os.mkfifo` or `os.mknod` is checked too.

```py

# snapshot: non-octal-permissions
os.mkfifo("foo", 640)  # Error
os.mkfifo("foo", 0o640)  # OK

# snapshot: non-octal-permissions
os.mknod("foo", 660)  # Error
os.mknod("foo", 0o660)  # OK
```

```snapshot
error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:37:18
   |
37 | os.mkfifo("foo", 640)  # Error
   |                  ^^^
info: Current value of 640 (0o1200) sets permissions: u=-w-, g=---, o=---
info: Suggested value of 0o640 sets permissions: u=rw-, g=r--, o=---
help: Replace with octal literal
   |
36 | # snapshot: non-octal-permissions
   - os.mkfifo("foo", 640)  # Error
37 + os.mkfifo("foo", 0o640)  # Error
38 | os.mkfifo("foo", 0o640)  # OK
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:41:17
   |
41 | os.mknod("foo", 660)  # Error
   |                 ^^^
info: Current value of 660 (0o1224) sets permissions: u=-w-, g=-w-, o=r--
info: Suggested value of 0o660 sets permissions: u=rw-, g=rw-, o=---
help: Replace with octal literal
   |
40 | # snapshot: non-octal-permissions
   - os.mknod("foo", 660)  # Error
41 + os.mknod("foo", 0o660)  # Error
42 | os.mknod("foo", 0o660)  # OK
   |
note: This is an unsafe fix and may change runtime behavior
```

For `os.open`, the mode follows the flags argument.

```py

# error: 28 [non-octal-permissions] "Non-octal mode"
os.open("foo", os.O_CREAT, 644)  # Error
os.open("foo", os.O_CREAT, 0o644)  # OK
```

Both a direct `Path` construction and a bound `Path` instance have their `chmod` mode checked.

```py

# error: 19 [non-octal-permissions] "Non-octal mode"
Path("bar").chmod(755)  # Error
Path("bar").chmod(0o755)  # OK

path = Path("bar")
# error: 12 [non-octal-permissions] "Non-octal mode"
path.chmod(755)  # Error
path.chmod(0o755)  # OK
```

The mode argument is also recognized by the `dbm` module and its GNU and NDBM backends.

```py

# error: 21 [non-octal-permissions] "Non-octal mode"
dbm.open("db", "r", 600)  # Error
dbm.open("db", "r", 0o600)  # OK

# error: 25 [non-octal-permissions] "Non-octal mode"
dbm.gnu.open("db", "r", 600)  # Error
dbm.gnu.open("db", "r", 0o600)  # OK

# error: 26 [non-octal-permissions] "Non-octal mode"
dbm.ndbm.open("db", "r", 600)  # Error
dbm.ndbm.open("db", "r", 0o600)  # OK
```

Decimal values that already equal common octal permission values still receive an unsafe
replacement.

```py

# snapshot: non-octal-permissions
os.fchmod(0, 256)  # 0o400
# snapshot: non-octal-permissions
os.fchmod(0, 493)  # 0o755
```

```snapshot
error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:70:14
   |
70 | os.fchmod(0, 256)  # 0o400
   |              ^^^
info: Current value of 256 (0o400) sets permissions: u=r--, g=---, o=---
info: Suggested value of 0o400 sets permissions: u=r--, g=---, o=---
help: Replace with octal literal
   |
69 | # snapshot: non-octal-permissions
   - os.fchmod(0, 256)  # 0o400
70 + os.fchmod(0, 0o400)  # 0o400
71 | # snapshot: non-octal-permissions
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:72:14
   |
72 | os.fchmod(0, 493)  # 0o755
   |              ^^^
info: Current value of 493 (0o755) sets permissions: u=rwx, g=r-x, o=r-x
info: Suggested value of 0o755 sets permissions: u=rwx, g=r-x, o=r-x
help: Replace with octal literal
   |
71 | # snapshot: non-octal-permissions
   - os.fchmod(0, 493)  # 0o755
72 + os.fchmod(0, 0o755)  # 0o755
73 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A multi-digit zero spelling receives a safe `0o` prefix
([#19010](https://github.com/astral-sh/ruff/issues/19010)).

```py

# snapshot: non-octal-permissions
os.chmod("foo", 000)  # Error
# snapshot: non-octal-permissions
os.chmod("foo", 0000)  # Error
```

```snapshot
error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:75:17
   |
75 | os.chmod("foo", 000)  # Error
   |                 ^^^
info: Current value of 000 (0o000) sets permissions: u=---, g=---, o=---
help: Replace with octal literal
   |
74 | # snapshot: non-octal-permissions
   - os.chmod("foo", 000)  # Error
75 + os.chmod("foo", 0o000)  # Error
76 | # snapshot: non-octal-permissions
   |


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:77:17
   |
77 | os.chmod("foo", 0000)  # Error
   |                 ^^^^
info: Current value of 0000 (0o000) sets permissions: u=---, g=---, o=---
help: Replace with octal literal
   |
76 | # snapshot: non-octal-permissions
   - os.chmod("foo", 0000)  # Error
77 + os.chmod("foo", 0o0000)  # Error
78 |
   |
```

Binary and hexadecimal zero modes are reported without fixes; a plain `0` is accepted.

```py

# snapshot: non-octal-permissions
os.chmod("foo", 0b0)  # Error
# snapshot: non-octal-permissions
os.chmod("foo", 0x0)  # Error
os.chmod("foo", 0)  # Ok

```

```snapshot
error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:80:17
   |
80 | os.chmod("foo", 0b0)  # Error
   |                 ^^^
info: Current value of 0b0 (0o000) sets permissions: u=---, g=---, o=---
help: Replace with octal literal


error[RUF064]: Non-octal mode
  --> src/mdtest_snippet.py:82:17
   |
82 | os.chmod("foo", 0x0)  # Error
   |                 ^^^
info: Current value of 0x0 (0o000) sets permissions: u=---, g=---, o=---
help: Replace with octal literal
```

<!-- fmt:on -->
