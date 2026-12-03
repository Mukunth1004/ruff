# `redundant-open-modes` (`UP015`)

```toml
target-version = "py315"
lint.select = ["UP015"]
```

## File-opening modes

Ruff removes a redundant mode argument, or replaces it with the equivalent reduced mode. These
fixes are safe.

<!-- fmt:off -->

```py
# snapshot: redundant-open-modes
open("foo", "U")
# snapshot: redundant-open-modes
open("foo", "Ur")
```

```snapshot
error[UP015]: Unnecessary mode argument
 --> src/mdtest_snippet.py:2:13
  |
2 | open("foo", "U")
  |             ^^^
help: Remove mode argument
  |
1 | # snapshot: redundant-open-modes
  - open("foo", "U")
2 + open("foo")
3 | # snapshot: redundant-open-modes
  |


error[UP015]: Unnecessary mode argument
 --> src/mdtest_snippet.py:4:13
  |
4 | open("foo", "Ur")
  |             ^^^^
help: Remove mode argument
  |
3 | # snapshot: redundant-open-modes
  - open("foo", "Ur")
4 + open("foo")
5 | # snapshot: redundant-open-modes
  |
```

Binary universal-newline modes reduce to `rb`.

```py
# snapshot: redundant-open-modes
open("foo", "Ub")
# snapshot: redundant-open-modes
open("foo", "rUb")
```

```snapshot
error[UP015]: Unnecessary modes, use `rb`
 --> src/mdtest_snippet.py:6:13
  |
6 | open("foo", "Ub")
  |             ^^^^
help: Replace with `rb`
  |
5 | # snapshot: redundant-open-modes
  - open("foo", "Ub")
6 + open("foo", "rb")
7 | # snapshot: redundant-open-modes
  |


error[UP015]: Unnecessary modes, use `rb`
 --> src/mdtest_snippet.py:8:13
  |
8 | open("foo", "rUb")
  |             ^^^^^
help: Replace with `rb`
  |
7 | # snapshot: redundant-open-modes
  - open("foo", "rUb")
8 + open("foo", "rb")
9 | # snapshot: redundant-open-modes
  |
```

The default read and text modes can be omitted, including when another keyword follows.

```py
# snapshot: redundant-open-modes
open("foo", "r")
# snapshot: redundant-open-modes
open("foo", "rt")
# snapshot: redundant-open-modes
open("f", "r", encoding="UTF-8")
```

```snapshot
error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:10:13
   |
10 | open("foo", "r")
   |             ^^^
help: Remove mode argument
   |
9  | # snapshot: redundant-open-modes
   - open("foo", "r")
10 + open("foo")
11 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:12:13
   |
12 | open("foo", "rt")
   |             ^^^^
help: Remove mode argument
   |
11 | # snapshot: redundant-open-modes
   - open("foo", "rt")
12 + open("foo")
13 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:14:11
   |
14 | open("f", "r", encoding="UTF-8")
   |           ^^^
help: Remove mode argument
   |
13 | # snapshot: redundant-open-modes
   - open("f", "r", encoding="UTF-8")
14 + open("f", encoding="UTF-8")
15 | # snapshot: redundant-open-modes
   |
```

Explicit text write modes reduce to `w`.

```py
# snapshot: redundant-open-modes
open("f", "wt")
# snapshot: redundant-open-modes
open("f", "tw")
```

```snapshot
error[UP015]: Unnecessary modes, use `w`
  --> src/mdtest_snippet.py:16:11
   |
16 | open("f", "wt")
   |           ^^^^
help: Replace with `w`
   |
15 | # snapshot: redundant-open-modes
   - open("f", "wt")
16 + open("f", "w")
17 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary modes, use `w`
  --> src/mdtest_snippet.py:18:11
   |
18 | open("f", "tw")
   |           ^^^^
help: Replace with `w`
   |
17 | # snapshot: redundant-open-modes
   - open("f", "tw")
18 + open("f", "w")
19 |
   |
```

The same reductions apply to `with` items.

```py

# snapshot: redundant-open-modes
with open("foo", "U") as f:
    pass
# error: 18 [redundant-open-modes] "Unnecessary mode argument"
with open("foo", "Ur") as f:
    pass
```

```snapshot
error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:21:18
   |
21 | with open("foo", "U") as f:
   |                  ^^^
help: Remove mode argument
   |
20 | # snapshot: redundant-open-modes
   - with open("foo", "U") as f:
21 + with open("foo") as f:
22 |     pass
   |
```

```py
# snapshot: redundant-open-modes
with open("foo", "Ub") as f:
    pass
# error: 18 [redundant-open-modes] "Unnecessary modes, use `rb`"
with open("foo", "rUb") as f:
    pass
# error: 18 [redundant-open-modes] "Unnecessary mode argument"
with open("foo", "r") as f:
    pass
# error: 18 [redundant-open-modes] "Unnecessary mode argument"
with open("foo", "rt") as f:
    pass
# error: 18 [redundant-open-modes] "Unnecessary mode argument"
with open("foo", "r", encoding="UTF-8") as f:
    pass
# error: 18 [redundant-open-modes] "Unnecessary modes, use `w`"
with open("foo", "wt") as f:
    pass

```

```snapshot
error[UP015]: Unnecessary modes, use `rb`
  --> src/mdtest_snippet.py:27:18
   |
27 | with open("foo", "Ub") as f:
   |                  ^^^^
help: Replace with `rb`
   |
26 | # snapshot: redundant-open-modes
   - with open("foo", "Ub") as f:
27 + with open("foo", "rb") as f:
28 |     pass
   |
```

A nested call in the filename argument does not affect mode handling.

```py
# snapshot: redundant-open-modes
open(f("a", "b", "c"), "U")
# snapshot: redundant-open-modes
open(f("a", "b", "c"), "Ub")

```

```snapshot
error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:46:24
   |
46 | open(f("a", "b", "c"), "U")
   |                        ^^^
help: Remove mode argument
   |
45 | # snapshot: redundant-open-modes
   - open(f("a", "b", "c"), "U")
46 + open(f("a", "b", "c"))
47 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary modes, use `rb`
  --> src/mdtest_snippet.py:48:24
   |
48 | open(f("a", "b", "c"), "Ub")
   |                        ^^^^
help: Replace with `rb`
   |
47 | # snapshot: redundant-open-modes
   - open(f("a", "b", "c"), "Ub")
48 + open(f("a", "b", "c"), "rb")
49 |
   |
```

```py
# error: 29 [redundant-open-modes] "Unnecessary mode argument"
with open(f("a", "b", "c"), "U") as f:
    pass
# error: 29 [redundant-open-modes] "Unnecessary modes, use `rb`"
with open(f("a", "b", "c"), "Ub") as f:
    pass

```

Each opening call in a multi-item `with` statement is checked separately.

```py
# snapshot: redundant-open-modes
# snapshot: redundant-open-modes
with open("foo", "U") as fa, open("bar", "U") as fb:
    pass
```

```snapshot
error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:59:18
   |
59 | with open("foo", "U") as fa, open("bar", "U") as fb:
   |                  ^^^
help: Remove mode argument
   |
58 | # snapshot: redundant-open-modes
   - with open("foo", "U") as fa, open("bar", "U") as fb:
59 + with open("foo") as fa, open("bar", "U") as fb:
60 |     pass
   |


error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:59:42
   |
59 | with open("foo", "U") as fa, open("bar", "U") as fb:
   |                                          ^^^
help: Remove mode argument
   |
58 | # snapshot: redundant-open-modes
   - with open("foo", "U") as fa, open("bar", "U") as fb:
59 + with open("foo", "U") as fa, open("bar") as fb:
60 |     pass
   |
```

```py
# snapshot: redundant-open-modes
# snapshot: redundant-open-modes
with open("foo", "Ub") as fa, open("bar", "Ub") as fb:
    pass

```

```snapshot
error[UP015]: Unnecessary modes, use `rb`
  --> src/mdtest_snippet.py:63:18
   |
63 | with open("foo", "Ub") as fa, open("bar", "Ub") as fb:
   |                  ^^^^
help: Replace with `rb`
   |
62 | # snapshot: redundant-open-modes
   - with open("foo", "Ub") as fa, open("bar", "Ub") as fb:
63 + with open("foo", "rb") as fa, open("bar", "Ub") as fb:
64 |     pass
   |


error[UP015]: Unnecessary modes, use `rb`
  --> src/mdtest_snippet.py:63:43
   |
63 | with open("foo", "Ub") as fa, open("bar", "Ub") as fb:
   |                                           ^^^^
help: Replace with `rb`
   |
62 | # snapshot: redundant-open-modes
   - with open("foo", "Ub") as fa, open("bar", "Ub") as fb:
63 + with open("foo", "Ub") as fa, open("bar", "rb") as fb:
64 |     pass
   |
```

A redundant keyword mode is removed whether it follows a positional argument, follows another
keyword, or comes first.

```py
# snapshot: redundant-open-modes
open("foo", mode="U")
# snapshot: redundant-open-modes
open(name="foo", mode="U")
# snapshot: redundant-open-modes
open(mode="U", name="foo")

```

```snapshot
error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:67:18
   |
67 | open("foo", mode="U")
   |                  ^^^
help: Remove mode argument
   |
66 | # snapshot: redundant-open-modes
   - open("foo", mode="U")
67 + open("foo")
68 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:69:23
   |
69 | open(name="foo", mode="U")
   |                       ^^^
help: Remove mode argument
   |
68 | # snapshot: redundant-open-modes
   - open(name="foo", mode="U")
69 + open(name="foo")
70 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary mode argument
  --> src/mdtest_snippet.py:71:11
   |
71 | open(mode="U", name="foo")
   |           ^^^
help: Remove mode argument
   |
70 | # snapshot: redundant-open-modes
   - open(mode="U", name="foo")
71 + open(name="foo")
72 |
   |
```

```py
# error: 23 [redundant-open-modes] "Unnecessary mode argument"
with open("foo", mode="U") as f:
    pass
# error: 28 [redundant-open-modes] "Unnecessary mode argument"
with open(name="foo", mode="U") as f:
    pass
# error: 16 [redundant-open-modes] "Unnecessary mode argument"
with open(mode="U", name="foo") as f:
    pass

```

A binary keyword mode is replaced without removing the keyword.

```py
# snapshot: redundant-open-modes
open("foo", mode="Ub")
# snapshot: redundant-open-modes
open(name="foo", mode="Ub")
# snapshot: redundant-open-modes
open(mode="Ub", name="foo")

```

```snapshot
error[UP015]: Unnecessary modes, use `rb`
  --> src/mdtest_snippet.py:84:18
   |
84 | open("foo", mode="Ub")
   |                  ^^^^
help: Replace with `rb`
   |
83 | # snapshot: redundant-open-modes
   - open("foo", mode="Ub")
84 + open("foo", mode="rb")
85 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary modes, use `rb`
  --> src/mdtest_snippet.py:86:23
   |
86 | open(name="foo", mode="Ub")
   |                       ^^^^
help: Replace with `rb`
   |
85 | # snapshot: redundant-open-modes
   - open(name="foo", mode="Ub")
86 + open(name="foo", mode="rb")
87 | # snapshot: redundant-open-modes
   |


error[UP015]: Unnecessary modes, use `rb`
  --> src/mdtest_snippet.py:88:11
   |
88 | open(mode="Ub", name="foo")
   |           ^^^^
help: Replace with `rb`
   |
87 | # snapshot: redundant-open-modes
   - open(mode="Ub", name="foo")
88 + open(mode="rb", name="foo")
89 |
   |
```

```py
# error: 23 [redundant-open-modes] "Unnecessary modes, use `rb`"
with open("foo", mode="Ub") as f:
    pass
# error: 28 [redundant-open-modes] "Unnecessary modes, use `rb`"
with open(name="foo", mode="Ub") as f:
    pass
# error: 16 [redundant-open-modes] "Unnecessary modes, use `rb`"
with open(mode="Ub", name="foo") as f:
    pass

```

Deletion preserves the other keyword arguments when `mode` appears near the beginning or end.

```py
# snapshot: redundant-open-modes
open(file="foo", mode='U', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
# snapshot: redundant-open-modes
open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None, mode='U')
```

```snapshot
error[UP015]: Unnecessary mode argument
   --> src/mdtest_snippet.py:101:23
    |
101 | open(file="foo", mode='U', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
    |                       ^^^
help: Remove mode argument
    |
100 | # snapshot: redundant-open-modes
    - open(file="foo", mode='U', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
101 + open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
102 | # snapshot: redundant-open-modes
    |


error[UP015]: Unnecessary mode argument
   --> src/mdtest_snippet.py:103:106
    |
103 | open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None, mode='U')
    |                                                                                                          ^^^
help: Remove mode argument
    |
102 | # snapshot: redundant-open-modes
    - open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None, mode='U')
103 + open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
104 | # snapshot: redundant-open-modes
    |
```

It also handles a mode between other keywords or as the first keyword.

```py
# snapshot: redundant-open-modes
open(file="foo", buffering=-1, encoding=None, errors=None, mode='U', newline=None, closefd=True, opener=None)
# snapshot: redundant-open-modes
open(mode='U', file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)

```

```snapshot
error[UP015]: Unnecessary mode argument
   --> src/mdtest_snippet.py:105:65
    |
105 | open(file="foo", buffering=-1, encoding=None, errors=None, mode='U', newline=None, closefd=True, opener=None)
    |                                                                 ^^^
help: Remove mode argument
    |
104 | # snapshot: redundant-open-modes
    - open(file="foo", buffering=-1, encoding=None, errors=None, mode='U', newline=None, closefd=True, opener=None)
105 + open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
106 | # snapshot: redundant-open-modes
    |


error[UP015]: Unnecessary mode argument
   --> src/mdtest_snippet.py:107:11
    |
107 | open(mode='U', file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
    |           ^^^
help: Remove mode argument
    |
106 | # snapshot: redundant-open-modes
    - open(mode='U', file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
107 + open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
108 |
    |
```

A nondefault reduced mode keeps the keyword in each position.

```py
# snapshot: redundant-open-modes
open(file="foo", mode='Ub', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
# error: 106 [redundant-open-modes] "Unnecessary modes, use `rb`"
open(file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None, mode='Ub')
# error: 65 [redundant-open-modes] "Unnecessary modes, use `rb`"
open(file="foo", buffering=-1, encoding=None, errors=None, mode='Ub', newline=None, closefd=True, opener=None)
# error: 11 [redundant-open-modes] "Unnecessary modes, use `rb`"
open(mode='Ub', file="foo", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)

```

```snapshot
error[UP015]: Unnecessary modes, use `rb`
   --> src/mdtest_snippet.py:110:23
    |
110 | open(file="foo", mode='Ub', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
    |                       ^^^^
help: Replace with `rb`
    |
109 | # snapshot: redundant-open-modes
    - open(file="foo", mode='Ub', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
110 + open(file="foo", mode="rb", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
111 | # error: 106 [redundant-open-modes] "Unnecessary modes, use `rb`"
    |
```

`aiofiles.open` is checked as well.

```py
import aiofiles

# snapshot: redundant-open-modes
aiofiles.open("foo", "U")
# error: 22 [redundant-open-modes] "Unnecessary mode argument"
aiofiles.open("foo", "r")
# snapshot: redundant-open-modes
aiofiles.open("foo", mode="r")

```

```snapshot
error[UP015]: Unnecessary mode argument
   --> src/mdtest_snippet.py:121:22
    |
121 | aiofiles.open("foo", "U")
    |                      ^^^
help: Remove mode argument
    |
120 | # snapshot: redundant-open-modes
    - aiofiles.open("foo", "U")
121 + aiofiles.open("foo")
122 | # error: 22 [redundant-open-modes] "Unnecessary mode argument"
    |


error[UP015]: Unnecessary mode argument
   --> src/mdtest_snippet.py:125:27
    |
125 | aiofiles.open("foo", mode="r")
    |                           ^^^
help: Remove mode argument
    |
124 | # snapshot: redundant-open-modes
    - aiofiles.open("foo", mode="r")
125 + aiofiles.open("foo")
126 |
    |
```

Nonredundant and invalid modes are not reported.

```py
open("foo", "r+")
open("foo", "rb")
open("foo", "r+b")
open("foo", "UU")
open("foo", "wtt")

```

<!-- fmt:on -->

## Quoted invalid annotation

A call embedded in a quoted annotation is still checked without panicking
([#11736](https://github.com/astral-sh/ruff/issues/11736)).

<!-- fmt:off -->

```py
# snapshot: redundant-open-modes
x: 'open("foo", "r")'


```

```snapshot
error[UP015]: Unnecessary mode argument
 --> src/mdtest_snippet.py:2:17
  |
2 | x: 'open("foo", "r")'
  |                 ^^^
help: Remove mode argument
  |
1 | # snapshot: redundant-open-modes
  - x: 'open("foo", "r")'
2 + x: 'open("foo")'
3 |
  |
```

<!-- fmt:on -->
