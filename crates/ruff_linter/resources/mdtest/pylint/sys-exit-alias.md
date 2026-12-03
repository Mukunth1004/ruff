# `sys-exit-alias` (`PLR1722`)

```toml
target-version = "py315"
lint.select = ["PLR1722"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Builtin calls without an import

<!-- fmt:off -->

Ruff reports the interactive `exit` and `quit` helpers and offers unsafe replacements that import `sys`.

```py
# snapshot: sys-exit-alias
exit(0)
# snapshot: sys-exit-alias
quit(0)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:2:1
  |
2 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 | # snapshot: sys-exit-alias
  - exit(0)
2 + import sys
3 + sys.exit(0)
4 | # snapshot: sys-exit-alias
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1722]: Use `sys.exit()` instead of `quit`
 --> src/mdtest_snippet.py:4:1
  |
4 | quit(0)
  | ^^^^
help: Replace `quit` with `sys.exit()`
  |
1 | # snapshot: sys-exit-alias
2 + import sys
3 | exit(0)
4 | # snapshot: sys-exit-alias
  - quit(0)
5 + sys.exit(0)
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The same replacement is available inside a function.

```py
def main():
    # snapshot: sys-exit-alias
    exit(2)
    # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
    quit(2)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:9:5
  |
9 |     exit(2)
  |     ^^^^
help: Replace `exit` with `sys.exit()`
   |
1  | # snapshot: sys-exit-alias
2  + import sys
3  | exit(0)
--------------------------------------------------------------------------------
9  |     # snapshot: sys-exit-alias
   -     exit(2)
10 +     sys.exit(2)
11 |     # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## An existing sys import

<!-- fmt:off -->

An existing `sys` import supplies the replacement at module scope.

```py
import sys

# snapshot: sys-exit-alias
exit(0)
# snapshot: sys-exit-alias
quit(0)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:4:1
  |
4 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
3 | # snapshot: sys-exit-alias
  - exit(0)
4 + sys.exit(0)
5 | # snapshot: sys-exit-alias
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1722]: Use `sys.exit()` instead of `quit`
 --> src/mdtest_snippet.py:6:1
  |
6 | quit(0)
  | ^^^^
help: Replace `quit` with `sys.exit()`
  |
5 | # snapshot: sys-exit-alias
  - quit(0)
6 + sys.exit(0)
7 |
  |
note: This is an unsafe fix and may change runtime behavior
```

A function can reuse that module binding.

```py
def main():
    # snapshot: sys-exit-alias
    exit(1)
    # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
    quit(1)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:11:5
   |
11 |     exit(1)
   |     ^^^^
help: Replace `exit` with `sys.exit()`
   |
10 |     # snapshot: sys-exit-alias
   -     exit(1)
11 +     sys.exit(1)
12 |     # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
   |
note: This is an unsafe fix and may change runtime behavior
```

If the function shadows `sys`, Ruff still reports the call but cannot safely identify an import binding for a fix.

```py
def main():
    sys = 1

    # snapshot: sys-exit-alias
    exit(1)
    # snapshot: sys-exit-alias
    quit(1)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:20:5
   |
20 |     exit(1)
   |     ^^^^
help: Replace `exit` with `sys.exit()`


error[PLR1722]: Use `sys.exit()` instead of `quit`
  --> src/mdtest_snippet.py:22:5
   |
22 |     quit(1)
   |     ^^^^
help: Replace `quit` with `sys.exit()`
```

<!-- fmt:on -->

## An aliased sys import

<!-- fmt:off -->

An existing alias is reused for module-level calls.

```py
import sys as sys2

# snapshot: sys-exit-alias
exit(0)
# snapshot: sys-exit-alias
quit(0)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:4:1
  |
4 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
3 | # snapshot: sys-exit-alias
  - exit(0)
4 + sys2.exit(0)
5 | # snapshot: sys-exit-alias
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1722]: Use `sys.exit()` instead of `quit`
 --> src/mdtest_snippet.py:6:1
  |
6 | quit(0)
  | ^^^^
help: Replace `quit` with `sys.exit()`
  |
5 | # snapshot: sys-exit-alias
  - quit(0)
6 + sys2.exit(0)
7 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The alias is also used inside a function.

```py
def main():
    # snapshot: sys-exit-alias
    exit(1)
    # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
    quit(1)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:11:5
   |
11 |     exit(1)
   |     ^^^^
help: Replace `exit` with `sys.exit()`
   |
10 |     # snapshot: sys-exit-alias
   -     exit(1)
11 +     sys2.exit(1)
12 |     # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## An imported exit function

<!-- fmt:off -->

An imported `sys.exit` is already valid; `quit` can be replaced using that binding.

```py
from sys import exit

exit(0)
# snapshot: sys-exit-alias
quit(0)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `quit`
 --> src/mdtest_snippet.py:5:1
  |
5 | quit(0)
  | ^^^^
help: Replace `quit` with `sys.exit()`
  |
4 | # snapshot: sys-exit-alias
  - quit(0)
5 + exit(0)
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The imported function can also be reused in another function.

```py
def main():
    exit(1)
    # snapshot: sys-exit-alias
    quit(1)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `quit`
  --> src/mdtest_snippet.py:11:5
   |
11 |     quit(1)
   |     ^^^^
help: Replace `quit` with `sys.exit()`
   |
10 |     # snapshot: sys-exit-alias
   -     quit(1)
11 +     exit(1)
12 |
   |
note: This is an unsafe fix and may change runtime behavior
```

If a local variable shadows `exit`, Ruff reports `quit` without offering a fix.

```py
def main():
    exit = 1

    exit(1)
    # snapshot: sys-exit-alias
    quit(1)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `quit`
  --> src/mdtest_snippet.py:19:5
   |
19 |     quit(1)
   |     ^^^^
help: Replace `quit` with `sys.exit()`
```

<!-- fmt:on -->

## An aliased exit function

<!-- fmt:off -->

Ruff can reuse an explicitly imported alias for `sys.exit`.

```py
from sys import exit as exit2

# snapshot: sys-exit-alias
exit(0)
# snapshot: sys-exit-alias
quit(0)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:4:1
  |
4 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
3 | # snapshot: sys-exit-alias
  - exit(0)
4 + exit2(0)
5 | # snapshot: sys-exit-alias
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1722]: Use `sys.exit()` instead of `quit`
 --> src/mdtest_snippet.py:6:1
  |
6 | quit(0)
  | ^^^^
help: Replace `quit` with `sys.exit()`
  |
5 | # snapshot: sys-exit-alias
  - quit(0)
6 + exit2(0)
7 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The alias remains available in function scope.

```py
def main():
    # snapshot: sys-exit-alias
    exit(1)
    # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
    quit(1)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:11:5
   |
11 |     exit(1)
   |     ^^^^
help: Replace `exit` with `sys.exit()`
   |
10 |     # snapshot: sys-exit-alias
   -     exit(1)
11 +     exit2(1)
12 |     # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## A wildcard sys import

<!-- fmt:off -->

A wildcard import does not supply a precise binding, so the fix adds an explicit `sys` import.

```py
from sys import *

# snapshot: sys-exit-alias
exit(0)
# snapshot: sys-exit-alias
quit(0)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:4:1
  |
4 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 | from sys import *
2 + import sys
3 |
4 | # snapshot: sys-exit-alias
  - exit(0)
5 + sys.exit(0)
6 | # snapshot: sys-exit-alias
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1722]: Use `sys.exit()` instead of `quit`
 --> src/mdtest_snippet.py:6:1
  |
6 | quit(0)
  | ^^^^
help: Replace `quit` with `sys.exit()`
  |
1 | from sys import *
2 + import sys
3 |
4 | # snapshot: sys-exit-alias
5 | exit(0)
6 | # snapshot: sys-exit-alias
  - quit(0)
7 + sys.exit(0)
8 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Function calls receive the same explicit import.

```py
def main():
    # snapshot: sys-exit-alias
    exit(1)
    # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
    quit(1)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:11:5
   |
11 |     exit(1)
   |     ^^^^
help: Replace `exit` with `sys.exit()`
   |
1  | from sys import *
2  + import sys
3  |
--------------------------------------------------------------------------------
11 |     # snapshot: sys-exit-alias
   -     exit(1)
12 +     sys.exit(1)
13 |     # error: 5 [sys-exit-alias] "Use `sys.exit()` instead of `quit`"
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Later definitions of exit and quit

<!-- fmt:off -->

Calls before the later definitions still resolve to the interactive builtins.

```py
# snapshot: sys-exit-alias
exit(0)
# snapshot: sys-exit-alias
quit(0)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:2:1
  |
2 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 | # snapshot: sys-exit-alias
  - exit(0)
2 + import sys
3 + sys.exit(0)
4 | # snapshot: sys-exit-alias
  |
note: This is an unsafe fix and may change runtime behavior


error[PLR1722]: Use `sys.exit()` instead of `quit`
 --> src/mdtest_snippet.py:4:1
  |
4 | quit(0)
  | ^^^^
help: Replace `quit` with `sys.exit()`
  |
1 | # snapshot: sys-exit-alias
2 + import sys
3 | exit(0)
4 | # snapshot: sys-exit-alias
  - quit(0)
5 + sys.exit(0)
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

Calls after the definitions, including those in a function, resolve to the defined names and are accepted.

```py
def exit(e):
    pass


def quit(e):
    pass


exit(1)
quit(1)


def main():
    exit(2)
    quit(2)

```

<!-- fmt:on -->

## A later unrelated import

<!-- fmt:off -->

For a call in a function, the fix inserts `sys` without moving the later unrelated import.

```py
def main():
    # snapshot: sys-exit-alias
    exit(0)


import functools

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:3:5
  |
3 |     exit(0)
  |     ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 + import sys
2 | def main():
3 |     # snapshot: sys-exit-alias
  -     exit(0)
4 +     sys.exit(0)
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## An earlier sys member import

<!-- fmt:off -->

The fix extends the existing `from sys` import when it precedes the call.

```py
from sys import argv


def main():
    # snapshot: sys-exit-alias
    exit(0)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:6:5
  |
6 |     exit(0)
  |     ^^^^
help: Replace `exit` with `sys.exit()`
  |
  - from sys import argv
1 + from sys import argv, exit
2 |
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## A later sys member import

<!-- fmt:off -->

The fix inserts a separate `import sys` before the function and leaves the later `from sys` import
in place.

```py
def main():
    # snapshot: sys-exit-alias
    exit(0)


from sys import argv

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:3:5
  |
3 |     exit(0)
  |     ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 + import sys
2 | def main():
3 |     # snapshot: sys-exit-alias
  -     exit(0)
4 +     sys.exit(0)
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## A guarded sys exit alias

<!-- fmt:off -->

An alias imported only under `TYPE_CHECKING` cannot be used for the runtime replacement, so this diagnostic has no fix.

```py
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from sys import exit as bar


def main():
    # snapshot: sys-exit-alias
    exit(0)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:9:5
  |
9 |     exit(0)
  |     ^^^^
help: Replace `exit` with `sys.exit()`
```

<!-- fmt:on -->

## A terminal wildcard import call

<!-- fmt:off -->

The explicit import is also inserted when the call is the last statement after a wildcard import.

```py
from sys import *

# snapshot: sys-exit-alias
exit(0)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:4:1
  |
4 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 | from sys import *
2 + import sys
3 |
4 | # snapshot: sys-exit-alias
  - exit(0)
5 + sys.exit(0)
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## An explicitly continued import

<!-- fmt:off -->

The import insertion preserves an explicit line continuation on the preceding import.

```py
import os \

# snapshot: sys-exit-alias
exit(0)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:4:1
  |
4 | exit(0)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
  - import os \
1 + import os; import sys \
2 |
3 | # snapshot: sys-exit-alias
  - exit(0)
4 + sys.exit(0)
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## A code keyword

<!-- fmt:off -->

The unsafe fix changes `exit(code=2)` into the positional call accepted by `sys.exit`.

```py
# snapshot: sys-exit-alias
exit(code=2)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:2:1
  |
2 | exit(code=2)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 | # snapshot: sys-exit-alias
  - exit(code=2)
2 + import sys
3 + sys.exit(2)
4 |
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Unpacked keyword arguments

<!-- fmt:off -->

Ruff reports an unpacked keyword argument without a fix, because the resulting call arguments are not known.

```py
code = {"code": 2}
# snapshot: sys-exit-alias
exit(**code)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:3:1
  |
3 | exit(**code)
  | ^^^^
help: Replace `exit` with `sys.exit()`
```

<!-- fmt:on -->

## A computed positional code

<!-- fmt:off -->

A computed positional exit code is retained by the replacement.

```py
success = True
if success:
    code = 0
else:
    code = 1
# snapshot: sys-exit-alias
exit(code)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:7:1
  |
7 | exit(code)
  | ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 + import sys
2 | success = True
--------------------------------------------------------------------------------
7 | # snapshot: sys-exit-alias
  - exit(code)
8 + sys.exit(code)
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Comments and argument forms

<!-- fmt:off -->

Comments inside a multiline positional call are preserved.

```py
def test_case_1():
    # comments preserved with a positional argument
    # snapshot: sys-exit-alias
    exit(  # comment
        1,  # 2
    )  # 3


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
 --> src/mdtest_snippet.py:4:5
  |
4 |     exit(  # comment
  |     ^^^^
help: Replace `exit` with `sys.exit()`
  |
1 + import sys
2 | def test_case_1():
3 |     # comments preserved with a positional argument
4 |     # snapshot: sys-exit-alias
  -     exit(  # comment
5 +     sys.exit(  # comment
6 |         1,  # 2
  |
note: This is an unsafe fix and may change runtime behavior
```

A single `code` keyword becomes a positional argument while its comments remain.

```py
def test_case_2():
    # comments preserved with a single keyword argument
    # snapshot: sys-exit-alias
    exit(  # comment
        code=1,  # 2
    )  # 3


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:12:5
   |
12 |     exit(  # comment
   |     ^^^^
help: Replace `exit` with `sys.exit()`
   |
1  + import sys
2  | def test_case_1():
--------------------------------------------------------------------------------
12 |     # snapshot: sys-exit-alias
   -     exit(  # comment
   -         code=1,  # 2
13 +     sys.exit(  # comment
14 +         1,  # 2
15 |     )  # 3
   |
note: This is an unsafe fix and may change runtime behavior
```

Multiple arguments are reported without a fix.

```py
def test_case_3():
    # multiple arguments are reported without a fix
    # snapshot: sys-exit-alias
    exit(2, 3, 4)


```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:20:5
   |
20 |     exit(2, 3, 4)
   |     ^^^^
help: Replace `exit` with `sys.exit()`
```

A starred positional argument can be preserved by the unsafe fix.

```py
def test_case_4():
    # a starred argument can be fixed
    codes = [1]
    # snapshot: sys-exit-alias
    exit(*codes)

```

```snapshot
error[PLR1722]: Use `sys.exit()` instead of `exit`
  --> src/mdtest_snippet.py:27:5
   |
27 |     exit(*codes)
   |     ^^^^
help: Replace `exit` with `sys.exit()`
   |
1  + import sys
2  | def test_case_1():
--------------------------------------------------------------------------------
27 |     # snapshot: sys-exit-alias
   -     exit(*codes)
28 +     sys.exit(*codes)
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
