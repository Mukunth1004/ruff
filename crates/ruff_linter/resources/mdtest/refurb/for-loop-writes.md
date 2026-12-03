# `for-loop-writes` (`FURB122`)

```toml
target-version = "py315"
lint.select = ["FURB122"]
```

## Writing successive values

A loop whose entire body writes one value to an open file can use `writelines`. An unchanged loop
value can be passed as the iterable directly; a transformed or different value needs a generator.

<!-- fmt:off -->

```py
from pathlib import Path

lines = ["line 1", "line 2", "line 3"]

```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for line in lines:
            f.write(line)

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
 --> src/mdtest_snippet.py:8:9
  |
8 | /         for line in lines:
9 | |             f.write(line)
  | |_________________________^
help: Replace with `f.writelines`
  |
7 |         # snapshot: for-loop-writes
  -         for line in lines:
  -             f.write(line)
8 +         f.writelines(lines)
9 |
  |
```

```py
def _():
    other_line = "other line"
    with Path("file").open("w") as f:
        # snapshot: for-loop-writes
        for line in lines:
            f.write(other_line)

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:15:9
   |
15 | /         for line in lines:
16 | |             f.write(other_line)
   | |_______________________________^
help: Replace with `f.writelines`
   |
14 |         # snapshot: for-loop-writes
   -         for line in lines:
   -             f.write(other_line)
15 +         f.writelines(other_line for line in lines)
16 |
   |
```

<!-- fmt:on -->

The same rule applies to files opened through `Path`, including binary files and values
transformed by a method.

<!-- fmt:off -->

```py
def _():
    with Path("file").open("w") as f:
        # error: [for-loop-writes] "Use of `f.write` in a for loop"
        for line in lines:
            f.write(line)

```

```py
def _():
    with Path("file").open("wb") as f:
        # snapshot: for-loop-writes
        for line in lines:
            f.write(line.encode())

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:27:9
   |
27 | /         for line in lines:
28 | |             f.write(line.encode())
   | |__________________________________^
help: Replace with `f.writelines`
   |
26 |         # snapshot: for-loop-writes
   -         for line in lines:
   -             f.write(line.encode())
27 +         f.writelines(line.encode() for line in lines)
28 |
   |
```

```py
def _():
    with Path("file").open("w") as f:
        # snapshot: for-loop-writes
        for line in lines:
            f.write(line.upper())

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:33:9
   |
33 | /         for line in lines:
34 | |             f.write(line.upper())
   | |_________________________________^
help: Replace with `f.writelines`
   |
32 |         # snapshot: for-loop-writes
   -         for line in lines:
   -             f.write(line.upper())
33 +         f.writelines(line.upper() for line in lines)
34 |
   |
```

<!-- fmt:on -->

Statements before the loop do not prevent the rewrite. Deleting a comment inside the loop makes
its fix unsafe.

<!-- fmt:off -->

```py
def _():
    with Path("file").open("w") as f:
        pass

        # error: [for-loop-writes] "Use of `f.write` in a for loop"
        for line in lines:
            f.write(line)

```

```py
def _():
    with open("file","w") as f:
        # snapshot: for-loop-writes
        for line in lines:
            # a really important comment
            f.write(line)

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:47:9
   |
47 | /         for line in lines:
48 | |             # a really important comment
49 | |             f.write(line)
   | |_________________________^
help: Replace with `f.writelines`
   |
46 |         # snapshot: for-loop-writes
   -         for line in lines:
   -             # a really important comment
   -             f.write(line)
47 +         f.writelines(lines)
48 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Unusual loop targets are preserved when the replacement needs a generator.

<!-- fmt:off -->

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for () in a:
            f.write(())

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:54:9
   |
54 | /         for () in a:
55 | |             f.write(())
   | |_______________________^
help: Replace with `f.writelines`
   |
53 |         # snapshot: for-loop-writes
   -         for () in a:
   -             f.write(())
54 +         f.writelines(() for () in a)
55 |
   |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for a, b, c in d:
            f.write((a, b))

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:60:9
   |
60 | /         for a, b, c in d:
61 | |             f.write((a, b))
   | |___________________________^
help: Replace with `f.writelines`
   |
59 |         # snapshot: for-loop-writes
   -         for a, b, c in d:
   -             f.write((a, b))
60 +         f.writelines((a, b) for a, b, c in d)
61 |
   |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for [(), [a.b], (c,)] in d:
            f.write(())

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:66:9
   |
66 | /         for [(), [a.b], (c,)] in d:
67 | |             f.write(())
   | |_______________________^
help: Replace with `f.writelines`
   |
65 |         # snapshot: for-loop-writes
   -         for [(), [a.b], (c,)] in d:
   -             f.write(())
66 +         f.writelines(() for [(), [a.b], (c,)] in d)
67 |
   |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for [([([a[b]],)],), [], (c[d],)] in e:
            f.write(())

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:72:9
   |
72 | /         for [([([a[b]],)],), [], (c[d],)] in e:
73 | |             f.write(())
   | |_______________________^
help: Replace with `f.writelines`
   |
71 |         # snapshot: for-loop-writes
   -         for [([([a[b]],)],), [], (c[d],)] in e:
   -             f.write(())
72 +         f.writelines(() for [([([a[b]],)],), [], (c[d],)] in e)
73 |
   |
```

<!-- fmt:on -->

An unparenthesized tuple iterable is parenthesized where needed in the replacement. A comment
inside the iterable is removed only by an unsafe fix. See [the tuple-iterable
regression](https://github.com/astral-sh/ruff/issues/15936).

<!-- fmt:off -->

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for char in "a", "b":
            f.write(char)

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:78:9
   |
78 | /         for char in "a", "b":
79 | |             f.write(char)
   | |_________________________^
help: Replace with `f.writelines`
   |
77 |         # snapshot: for-loop-writes
   -         for char in "a", "b":
   -             f.write(char)
78 +         f.writelines(("a", "b"))
79 |
   |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for char in "a", "b":
            f.write(f"{char}")

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:84:9
   |
84 | /         for char in "a", "b":
85 | |             f.write(f"{char}")
   | |______________________________^
help: Replace with `f.writelines`
   |
83 |         # snapshot: for-loop-writes
   -         for char in "a", "b":
   -             f.write(f"{char}")
84 +         f.writelines(f"{char}" for char in ("a", "b"))
85 |
   |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for char in (
            "a",  # Comment
            "b"
        ):
            f.write(f"{char}")

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
  --> src/mdtest_snippet.py:90:9
   |
90 | /         for char in (
91 | |             "a",  # Comment
92 | |             "b"
93 | |         ):
94 | |             f.write(f"{char}")
   | |______________________________^
help: Replace with `f.writelines`
   |
89 |         # snapshot: for-loop-writes
   -         for char in (
90 +         f.writelines(f"{char}" for char in (
91 |             "a",  # Comment
92 |             "b"
   -         ):
   -             f.write(f"{char}")
93 +         ))
94 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

Other loops remain unchanged when the receiver is not an open-file binding, the loop has
additional statements or an `else`, it is async, or the call does not write a value.

<!-- fmt:off -->

```py
def _():
    for line in lines:
        Path("file").open("w").write(line)


def _():
    with Path("file").open("w") as f:
        for line in lines:
            pass

            f.write(line)


def _():
    with Path("file").open("w") as f:
        for line in lines:
            f.write(line)
        else:
            pass


async def func():
    with Path("file").open("w") as f:
        async for line in lines:  # type: ignore
            f.write(line)


def _():
    with Path("file").open("w") as f:
        for line in lines:
            f.write()  # type: ignore

```

<!-- fmt:on -->

The loop target must not escape into a global, nonlocal, existing, or later-used binding.

<!-- fmt:off -->

```py
def _():
    with open("file", "w") as f:
        global CURRENT_LINE
        for CURRENT_LINE in lines:
            f.write(CURRENT_LINE)


def _():
    foo = 1
    def __():
        with open("file", "w") as f:
            nonlocal foo
            for foo in lines:
                f.write(foo)


def _():
    with open("file", "w") as f:
        line = ''
        for line in lines:
            f.write(line)


def _():
    with open("file", "w") as f:
        for a, b, c in d:
            f.write((a, b))
        print(a)


def _():
    with open("file", "w") as f:
        for [*[*a]], b, [[c]] in d:
            f.write((a, b))
        print(c)


def _():
    with open("file", "w") as f:
        global global_foo
        for [a, b, (global_foo, c)] in d:
            f.write((a, b))

```

<!-- fmt:on -->

Lambda and conditional iterables receive parentheses inside a generator expression, but not when
passed directly as the `writelines` argument. Existing parentheses are retained. See [the
iterable-expression regression](https://github.com/astral-sh/ruff/issues/18590).

<!-- fmt:off -->

```py
def _():
    with Path("file.txt").open("w", encoding="utf-8") as f:
        # snapshot: for-loop-writes
        for l in lambda: 0:
            f.write(f"[{l}]")

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
   --> src/mdtest_snippet.py:174:9
    |
174 | /         for l in lambda: 0:
175 | |             f.write(f"[{l}]")
    | |_____________________________^
help: Replace with `f.writelines`
    |
173 |         # snapshot: for-loop-writes
    -         for l in lambda: 0:
    -             f.write(f"[{l}]")
174 +         f.writelines(f"[{l}]" for l in (lambda: 0))
175 |
    |
```

```py
def _():
    with Path("file.txt").open("w", encoding="utf-8") as f:
        # snapshot: for-loop-writes
        for l in (1,) if True else (2,):
            f.write(f"[{l}]")

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
   --> src/mdtest_snippet.py:180:9
    |
180 | /         for l in (1,) if True else (2,):
181 | |             f.write(f"[{l}]")
    | |_____________________________^
help: Replace with `f.writelines`
    |
179 |         # snapshot: for-loop-writes
    -         for l in (1,) if True else (2,):
    -             f.write(f"[{l}]")
180 +         f.writelines(f"[{l}]" for l in ((1,) if True else (2,)))
181 |
    |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for line in lambda: 0:
            f.write(line)

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
   --> src/mdtest_snippet.py:186:9
    |
186 | /         for line in lambda: 0:
187 | |             f.write(line)
    | |_________________________^
help: Replace with `f.writelines`
    |
185 |         # snapshot: for-loop-writes
    -         for line in lambda: 0:
    -             f.write(line)
186 +         f.writelines(lambda: 0)
187 |
    |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for line in (1,) if True else (2,):
            f.write(line)

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
   --> src/mdtest_snippet.py:192:9
    |
192 | /         for line in (1,) if True else (2,):
193 | |             f.write(line)
    | |_________________________^
help: Replace with `f.writelines`
    |
191 |         # snapshot: for-loop-writes
    -         for line in (1,) if True else (2,):
    -             f.write(line)
192 +         f.writelines((1,) if True else (2,))
193 |
    |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for line in (lambda: 0):
            f.write(f"{line}")

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
   --> src/mdtest_snippet.py:198:9
    |
198 | /         for line in (lambda: 0):
199 | |             f.write(f"{line}")
    | |______________________________^
help: Replace with `f.writelines`
    |
197 |         # snapshot: for-loop-writes
    -         for line in (lambda: 0):
    -             f.write(f"{line}")
198 +         f.writelines(f"{line}" for line in (lambda: 0))
199 |
    |
```

```py
def _():
    with open("file", "w") as f:
        # snapshot: for-loop-writes
        for line in ((1,) if True else (2,)):
            f.write(f"{line}")

```

```snapshot
error[FURB122]: Use of `f.write` in a for loop
   --> src/mdtest_snippet.py:204:9
    |
204 | /         for line in ((1,) if True else (2,)):
205 | |             f.write(f"{line}")
    | |______________________________^
help: Replace with `f.writelines`
    |
203 |         # snapshot: for-loop-writes
    -         for line in ((1,) if True else (2,)):
    -             f.write(f"{line}")
204 +         f.writelines(f"{line}" for line in ((1,) if True else (2,)))
    |
```

<!-- fmt:on -->
