# `subprocess-run-with-piped-stdout-and-stderr` (`UP022`)

```toml
target-version = "py315"
lint.select = ["UP022"]
```

## Capturing both output streams

Ruff reports `subprocess.run` calls that send both output streams to `subprocess.PIPE`. The unsafe
fix replaces the first pipe keyword with `capture_output=True` and removes the other.

<!-- fmt:off -->

Directly imported and qualified calls receive the same `capture_output=True` replacement.

```py
from subprocess import run
import subprocess

# snapshot: subprocess-run-with-piped-stdout-and-stderr
output = run(["foo"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
 --> src/mdtest_snippet.py:5:10
  |
5 | output = run(["foo"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
  |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `capture_output` keyword argument
  |
4 | # snapshot: subprocess-run-with-piped-stdout-and-stderr
  - output = run(["foo"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
5 + output = run(["foo"], capture_output=True)
6 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: subprocess-run-with-piped-stdout-and-stderr
output = subprocess.run(["foo"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
 --> src/mdtest_snippet.py:8:10
  |
8 | output = subprocess.run(["foo"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
  |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `capture_output` keyword argument
  |
7 | # snapshot: subprocess-run-with-piped-stdout-and-stderr
  - output = subprocess.run(["foo"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
8 + output = subprocess.run(["foo"], capture_output=True)
9 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The replacement respects argument order and preserves unrelated arguments.

```py

# snapshot: subprocess-run-with-piped-stdout-and-stderr
output = subprocess.run(stdout=subprocess.PIPE, args=["foo"],  stderr=subprocess.PIPE)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:11:10
   |
11 | output = subprocess.run(stdout=subprocess.PIPE, args=["foo"],  stderr=subprocess.PIPE)
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `capture_output` keyword argument
   |
10 | # snapshot: subprocess-run-with-piped-stdout-and-stderr
   - output = subprocess.run(stdout=subprocess.PIPE, args=["foo"],  stderr=subprocess.PIPE)
11 + output = subprocess.run(capture_output=True, args=["foo"])
12 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: subprocess-run-with-piped-stdout-and-stderr
output = subprocess.run(
    ["foo"], stdout=subprocess.PIPE, check=True, stderr=subprocess.PIPE
)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:14:10
   |
14 |   output = subprocess.run(
   |  __________^
15 | |     ["foo"], stdout=subprocess.PIPE, check=True, stderr=subprocess.PIPE
16 | | )
   | |_^
help: Replace with `capture_output` keyword argument
   |
14 | output = subprocess.run(
   -     ["foo"], stdout=subprocess.PIPE, check=True, stderr=subprocess.PIPE
15 +     ["foo"], capture_output=True, check=True
16 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: subprocess-run-with-piped-stdout-and-stderr
output = subprocess.run(
    ["foo"], stderr=subprocess.PIPE, check=True, stdout=subprocess.PIPE
)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:19:10
   |
19 |   output = subprocess.run(
   |  __________^
20 | |     ["foo"], stderr=subprocess.PIPE, check=True, stdout=subprocess.PIPE
21 | | )
   | |_^
help: Replace with `capture_output` keyword argument
   |
19 | output = subprocess.run(
   -     ["foo"], stderr=subprocess.PIPE, check=True, stdout=subprocess.PIPE
20 +     ["foo"], capture_output=True, check=True
21 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: subprocess-run-with-piped-stdout-and-stderr
output = subprocess.run(
    ["foo"],
    stdout=subprocess.PIPE,
    check=True,
    stderr=subprocess.PIPE,
    text=True,
    encoding="utf-8",
    close_fds=True,
)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:24:10
   |
24 |   output = subprocess.run(
   |  __________^
25 | |     ["foo"],
26 | |     stdout=subprocess.PIPE,
27 | |     check=True,
28 | |     stderr=subprocess.PIPE,
29 | |     text=True,
30 | |     encoding="utf-8",
31 | |     close_fds=True,
32 | | )
   | |_^
help: Replace with `capture_output` keyword argument
   |
25 |     ["foo"],
   -     stdout=subprocess.PIPE,
26 +     capture_output=True,
27 |     check=True,
   -     stderr=subprocess.PIPE,
28 |     text=True,
   |
note: This is an unsafe fix and may change runtime behavior
```

Indented calls retain the same keyword edits.

```py

if output:
    # snapshot: subprocess-run-with-piped-stdout-and-stderr
    output = subprocess.run(
        ["foo"],
        stdout=subprocess.PIPE,
        check=True,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:36:14
   |
36 |       output = subprocess.run(
   |  ______________^
37 | |         ["foo"],
38 | |         stdout=subprocess.PIPE,
39 | |         check=True,
40 | |         stderr=subprocess.PIPE,
41 | |         text=True,
42 | |         encoding="utf-8",
43 | |     )
   | |_____^
help: Replace with `capture_output` keyword argument
   |
37 |         ["foo"],
   -         stdout=subprocess.PIPE,
38 +         capture_output=True,
39 |         check=True,
   -         stderr=subprocess.PIPE,
40 |         text=True,
   |
note: This is an unsafe fix and may change runtime behavior
```

If `capture_output` is already present, Ruff reports the call without offering a fix.

```py

# snapshot: subprocess-run-with-piped-stdout-and-stderr
output = subprocess.run(
    ["foo"], stdout=subprocess.PIPE, capture_output=True, stderr=subprocess.PIPE
)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:46:10
   |
46 |   output = subprocess.run(
   |  __________^
47 | |     ["foo"], stdout=subprocess.PIPE, capture_output=True, stderr=subprocess.PIPE
48 | | )
   | |_^
help: Replace with `capture_output` keyword argument
```

```py

# error: 10 [subprocess-run-with-piped-stdout-and-stderr] "Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`"
output = subprocess.run(
    ["foo"], stdout=subprocess.PIPE, capture_output=False, stderr=subprocess.PIPE
)

# error: 10 [subprocess-run-with-piped-stdout-and-stderr] "Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`"
output = subprocess.run(
    ["foo"], capture_output=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE
)
```

Parentheses around either removed value are handled even when another keyword follows.

```py

# A removed keyword argument with a parenthesized value that is not the last argument
# snapshot: subprocess-run-with-piped-stdout-and-stderr
subprocess.run(["foo"], stdout=subprocess.PIPE, stderr=(subprocess.PIPE), text=True)
```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:62:1
   |
62 | subprocess.run(["foo"], stdout=subprocess.PIPE, stderr=(subprocess.PIPE), text=True)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `capture_output` keyword argument
   |
61 | # snapshot: subprocess-run-with-piped-stdout-and-stderr
   - subprocess.run(["foo"], stdout=subprocess.PIPE, stderr=(subprocess.PIPE), text=True)
62 + subprocess.run(["foo"], capture_output=True, text=True)
63 | # snapshot: subprocess-run-with-piped-stdout-and-stderr
   |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: subprocess-run-with-piped-stdout-and-stderr
subprocess.run(["foo"], stdout=(subprocess.PIPE), stderr=subprocess.PIPE, text=True)

```

```snapshot
error[UP022]: Prefer `capture_output` over sending `stdout` and `stderr` to `PIPE`
  --> src/mdtest_snippet.py:64:1
   |
64 | subprocess.run(["foo"], stdout=(subprocess.PIPE), stderr=subprocess.PIPE, text=True)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `capture_output` keyword argument
   |
63 | # snapshot: subprocess-run-with-piped-stdout-and-stderr
   - subprocess.run(["foo"], stdout=(subprocess.PIPE), stderr=subprocess.PIPE, text=True)
64 + subprocess.run(["foo"], capture_output=True, text=True)
65 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Unrelated `PIPE` names and values other than `subprocess.PIPE` are not reported.

```py
# OK
from foo import PIPE
subprocess.run(["foo"], stdout=PIPE, stderr=PIPE)
run(["foo"], stdout=None, stderr=PIPE)

```

<!-- fmt:on -->
