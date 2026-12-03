# `unnecessary-empty-iterable-within-deque-call` (`RUF037`)

```toml
target-version = "py315"
lint.select = ["RUF037"]
```

## Empty deque iterables

<!-- fmt:off -->

Constructing a `collections.deque` with an empty iterable is reported. The safe fix removes that
argument and retains a keyword `maxlen`.

```py
import collections
from collections import deque


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    queue = collections.deque([])  # RUF037


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    queue = collections.deque([], maxlen=10)  # RUF037
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
 --> src/mdtest_snippet.py:7:13
  |
7 |     queue = collections.deque([])  # RUF037
  |             ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `deque()`
  |
6 |     # snapshot: unnecessary-empty-iterable-within-deque-call
  -     queue = collections.deque([])  # RUF037
7 +     queue = collections.deque()  # RUF037
8 |
  |


error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:12:13
   |
12 |     queue = collections.deque([], maxlen=10)  # RUF037
   |             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `deque(maxlen=...)`
   |
11 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     queue = collections.deque([], maxlen=10)  # RUF037
12 +     queue = collections.deque(maxlen=10)  # RUF037
13 |
   |
```

A directly imported `deque` recognizes empty list, tuple, dictionary, and builtin `set()`
arguments.

```py


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    queue = deque([])  # RUF037


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    queue = deque(())  # RUF037


def f():
    # error: 13 [unnecessary-empty-iterable-within-deque-call] "Unnecessary empty iterable within a deque call"
    queue = deque({})  # RUF037


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    queue = deque(set())  # RUF037
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:17:13
   |
17 |     queue = deque([])  # RUF037
   |             ^^^^^^^^^
help: Replace with `deque()`
   |
16 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     queue = deque([])  # RUF037
17 +     queue = deque()  # RUF037
18 |
   |


error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:22:13
   |
22 |     queue = deque(())  # RUF037
   |             ^^^^^^^^^
help: Replace with `deque()`
   |
21 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     queue = deque(())  # RUF037
22 +     queue = deque()  # RUF037
23 |
   |


error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:32:13
   |
32 |     queue = deque(set())  # RUF037
   |             ^^^^^^^^^^^^
help: Replace with `deque()`
   |
31 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     queue = deque(set())  # RUF037
32 +     queue = deque()  # RUF037
33 |
   |
```

A shadowed `deque` name is not recognized as the library class, and a shadowed `set` is not
recognized as the builtin.

```py


def f():
    class FakeDeque:
        pass

    deque = FakeDeque
    queue = deque([])  # Ok


def f():
    class FakeSet:
        pass

    set = FakeSet
    queue = deque(set())  # Ok
```

A nonempty iterable or a call with no iterable is accepted.

```py


def f():
    queue = deque([1, 2])  # Ok


def f():
    queue = deque([1, 2], maxlen=10)  # Ok


def f():
    queue = deque()  # Ok
```

The fix preserves parentheses around the callee and the surrounding expression.

```py

def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    x = 0 or(deque)([])
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:64:13
   |
64 |     x = 0 or(deque)([])
   |             ^^^^^^^^^^^
help: Replace with `deque()`
   |
63 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     x = 0 or(deque)([])
64 +     x = 0 or(deque)()
65 |
   |
```

A starred positional argument makes the fix unavailable. An unpacked keyword argument or an
unknown keyword still receives an unsafe fix
([#18612](https://github.com/astral-sh/ruff/issues/18612)).

```py


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    deque([], *[10])  # RUF037 but no fix
    # snapshot: unnecessary-empty-iterable-within-deque-call
    deque([], **{"maxlen": 10})  # RUF037
    # snapshot: unnecessary-empty-iterable-within-deque-call
    deque([], foo=1)  # RUF037

```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:69:5
   |
69 |     deque([], *[10])  # RUF037 but no fix
   |     ^^^^^^^^^^^^^^^^
help: Replace with `deque()`


error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:71:5
   |
71 |     deque([], **{"maxlen": 10})  # RUF037
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `deque()`
   |
70 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     deque([], **{"maxlen": 10})  # RUF037
71 +     deque(**{"maxlen": 10})  # RUF037
72 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   |
note: This is an unsafe fix and may change runtime behavior


error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:73:5
   |
73 |     deque([], foo=1)  # RUF037
   |     ^^^^^^^^^^^^^^^^
help: Replace with `deque()`
   |
72 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     deque([], foo=1)  # RUF037
73 +     deque(foo=1)  # RUF037
74 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Ruff does not inspect the contents of `*args` and `**kwargs` to find an empty iterable.

```py

def f():
    deque(*([], 10))  # Ok
    deque(**{"iterable": [], "maxlen": 10})  # Ok
```

Removing an empty iterable can delete comments inside the call; that fix is unsafe, while a
trailing comment outside the call is preserved.

```py

def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    deque(  # a comment in deque, deleted
        [  # a comment _in_ the list, deleted
        ],  # a comment after the list, deleted
        maxlen=10,  # a comment on maxlen, deleted
        )  # only this is preserved
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:82:5
   |
82 | /     deque(  # a comment in deque, deleted
83 | |         [  # a comment _in_ the list, deleted
84 | |         ],  # a comment after the list, deleted
85 | |         maxlen=10,  # a comment on maxlen, deleted
86 | |         )  # only this is preserved
   | |_________^
help: Replace with `deque(maxlen=...)`
   |
81 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     deque(  # a comment in deque, deleted
   -         [  # a comment _in_ the list, deleted
   -         ],  # a comment after the list, deleted
   -         maxlen=10,  # a comment on maxlen, deleted
   -         )  # only this is preserved
82 +     deque(maxlen=10)  # only this is preserved
83 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A positional `maxlen` becomes a keyword argument.

```py


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    deque([], 10)
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:91:5
   |
91 |     deque([], 10)
   |     ^^^^^^^^^^^^^
help: Replace with `deque(maxlen=...)`
   |
90 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     deque([], 10)
91 +     deque(maxlen=10)
92 |
   |
```

If `iterable` is also supplied by keyword, the fix keeps that iterable and is unsafe.

```py


def f():
    # snapshot: unnecessary-empty-iterable-within-deque-call
    deque([], iterable=[])
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:96:5
   |
96 |     deque([], iterable=[])
   |     ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `deque()`
   |
95 |     # snapshot: unnecessary-empty-iterable-within-deque-call
   -     deque([], iterable=[])
96 +     deque([])
97 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Empty strings, bytes, and f-strings are also unnecessary, including implicitly concatenated
strings. Nonempty equivalents are accepted
([#18854](https://github.com/astral-sh/ruff/issues/18854)).

```py

# snapshot: unnecessary-empty-iterable-within-deque-call
deque("")
# snapshot: unnecessary-empty-iterable-within-deque-call
deque(b"")
# snapshot: unnecessary-empty-iterable-within-deque-call
deque(f"")
# snapshot: unnecessary-empty-iterable-within-deque-call
deque(f"" "")
# snapshot: unnecessary-empty-iterable-within-deque-call
deque(f"" f"")
deque("abc") # OK
deque(b"abc") # OK
deque(f"" "a")  # OK
deque(f"{x}" "")  # OK
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
  --> src/mdtest_snippet.py:99:1
   |
99 | deque("")
   | ^^^^^^^^^
help: Replace with `deque()`
    |
98  | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque("")
99  + deque()
100 | # snapshot: unnecessary-empty-iterable-within-deque-call
    |


error[RUF037]: Unnecessary empty iterable within a deque call
   --> src/mdtest_snippet.py:101:1
    |
101 | deque(b"")
    | ^^^^^^^^^^
help: Replace with `deque()`
    |
100 | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque(b"")
101 + deque()
102 | # snapshot: unnecessary-empty-iterable-within-deque-call
    |


error[RUF037]: Unnecessary empty iterable within a deque call
   --> src/mdtest_snippet.py:103:1
    |
103 | deque(f"")
    | ^^^^^^^^^^
help: Replace with `deque()`
    |
102 | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque(f"")
103 + deque()
104 | # snapshot: unnecessary-empty-iterable-within-deque-call
    |


error[RUF037]: Unnecessary empty iterable within a deque call
   --> src/mdtest_snippet.py:105:1
    |
105 | deque(f"" "")
    | ^^^^^^^^^^^^^
help: Replace with `deque()`
    |
104 | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque(f"" "")
105 + deque()
106 | # snapshot: unnecessary-empty-iterable-within-deque-call
    |


error[RUF037]: Unnecessary empty iterable within a deque call
   --> src/mdtest_snippet.py:107:1
    |
107 | deque(f"" f"")
    | ^^^^^^^^^^^^^^
help: Replace with `deque()`
    |
106 | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque(f"" f"")
107 + deque()
108 | deque("abc") # OK
    |
```

An empty template string or concatenation of empty template strings is reported; a template with
an interpolation is accepted ([#19951](https://github.com/astral-sh/ruff/issues/19951)).

```py

# snapshot: unnecessary-empty-iterable-within-deque-call
deque(t"")
# snapshot: unnecessary-empty-iterable-within-deque-call
deque(t""  t"")
deque(t"{""}") # OK
```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
   --> src/mdtest_snippet.py:114:1
    |
114 | deque(t"")
    | ^^^^^^^^^^
help: Replace with `deque()`
    |
113 | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque(t"")
114 + deque()
115 | # snapshot: unnecessary-empty-iterable-within-deque-call
    |


error[RUF037]: Unnecessary empty iterable within a deque call
   --> src/mdtest_snippet.py:116:1
    |
116 | deque(t""  t"")
    | ^^^^^^^^^^^^^^^
help: Replace with `deque()`
    |
115 | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque(t""  t"")
116 + deque()
117 | deque(t"{""}") # OK
    |
```

An interpolation of an empty string produces an empty f-string and is reported. Bytes, debug
text, conversions, and formatting can make the result nonempty
([#20050](https://github.com/astral-sh/ruff/issues/20050)).

```py

# snapshot: unnecessary-empty-iterable-within-deque-call
deque(f"{""}")  # RUF037

deque(f"{b""}")
deque(f"{""=}")
deque(f"{""!a}")
deque(f"{""!r}")
deque(f"{"":1}")

```

```snapshot
error[RUF037]: Unnecessary empty iterable within a deque call
   --> src/mdtest_snippet.py:120:1
    |
120 | deque(f"{""}")  # RUF037
    | ^^^^^^^^^^^^^^
help: Replace with `deque()`
    |
119 | # snapshot: unnecessary-empty-iterable-within-deque-call
    - deque(f"{""}")  # RUF037
120 + deque()  # RUF037
121 |
    |
```

<!-- fmt:on -->
