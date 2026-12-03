# `print-empty-string` (`FURB105`)

```toml
target-version = "py315"
lint.select = ["FURB105"]
```

## Empty arguments and separators

An empty string contributes no output when it is the only positional argument. Redundant
separators can be removed too, while an `end` argument is retained.

<!-- fmt:off -->

```py
# snapshot: print-empty-string
print("")
# snapshot: print-empty-string
print("", sep=",")
# snapshot: print-empty-string
print("", end="bar")
# snapshot: print-empty-string
print("", sep=",", end="bar")
# snapshot: print-empty-string
print(sep="")

```

```snapshot
error[FURB105]: Unnecessary empty string passed to `print`
 --> src/mdtest_snippet.py:2:1
  |
2 | print("")
  | ^^^^^^^^^
help: Remove empty string
  |
1 | # snapshot: print-empty-string
  - print("")
2 + print()
3 | # snapshot: print-empty-string
  |


error[FURB105]: Unnecessary empty string and separator passed to `print`
 --> src/mdtest_snippet.py:4:1
  |
4 | print("", sep=",")
  | ^^^^^^^^^^^^^^^^^^
help: Remove empty string and separator
  |
3 | # snapshot: print-empty-string
  - print("", sep=",")
4 + print()
5 | # snapshot: print-empty-string
  |


error[FURB105]: Unnecessary empty string passed to `print`
 --> src/mdtest_snippet.py:6:1
  |
6 | print("", end="bar")
  | ^^^^^^^^^^^^^^^^^^^^
help: Remove empty string
  |
5 | # snapshot: print-empty-string
  - print("", end="bar")
6 + print(end="bar")
7 | # snapshot: print-empty-string
  |


error[FURB105]: Unnecessary empty string and separator passed to `print`
 --> src/mdtest_snippet.py:8:1
  |
8 | print("", sep=",", end="bar")
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove empty string and separator
  |
7 | # snapshot: print-empty-string
  - print("", sep=",", end="bar")
8 + print(end="bar")
9 | # snapshot: print-empty-string
  |


error[FURB105]: Unnecessary separator passed to `print`
  --> src/mdtest_snippet.py:10:1
   |
10 | print(sep="")
   | ^^^^^^^^^^^^^
help: Remove separator
   |
9  | # snapshot: print-empty-string
   - print(sep="")
10 + print()
11 |
   |
```

<!-- fmt:on -->

Several empty strings can be removed when the separator is empty. The fix keeps the requested
ending.

<!-- fmt:off -->

```py
# error: [print-empty-string] "Unnecessary empty string and separator passed to `print`"
print("", sep="")
# snapshot: print-empty-string
print("", "", sep="")
# snapshot: print-empty-string
print("", "", sep="", end="")
# error: [print-empty-string] "Unnecessary empty string and separator passed to `print`"
print("", "", sep="", end="bar")
# error: [print-empty-string] "Unnecessary empty string and separator passed to `print`"
print("", sep="", end="bar")
# snapshot: print-empty-string
print(sep="", end="bar")

```

```snapshot
error[FURB105]: Unnecessary empty string and separator passed to `print`
  --> src/mdtest_snippet.py:15:1
   |
15 | print("", "", sep="")
   | ^^^^^^^^^^^^^^^^^^^^^
help: Remove empty string and separator
   |
14 | # snapshot: print-empty-string
   - print("", "", sep="")
15 + print()
16 | # snapshot: print-empty-string
   |


error[FURB105]: Unnecessary empty string and separator passed to `print`
  --> src/mdtest_snippet.py:17:1
   |
17 | print("", "", sep="", end="")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove empty string and separator
   |
16 | # snapshot: print-empty-string
   - print("", "", sep="", end="")
17 + print(end="")
18 | # error: [print-empty-string] "Unnecessary empty string and separator passed to `print`"
   |


error[FURB105]: Unnecessary separator passed to `print`
  --> src/mdtest_snippet.py:23:1
   |
23 | print(sep="", end="bar")
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove separator
   |
22 | # snapshot: print-empty-string
   - print(sep="", end="bar")
23 + print(end="bar")
24 |
   |
```

<!-- fmt:on -->

An empty leading, trailing, or middle argument can be removed when it does not contribute a
separator. Starred positional arguments and keyword unpacking keep their original form.

<!-- fmt:off -->

```py
# snapshot: print-empty-string
print("", "foo", sep="")
# snapshot: print-empty-string
print("foo", "", sep="")
# snapshot: print-empty-string
print("foo", "", "bar", sep="")
print("", *args)
# snapshot: print-empty-string
print("", *args, sep="")
# snapshot: print-empty-string
print("", **kwargs)

```

```snapshot
error[FURB105]: Unnecessary empty string and separator passed to `print`
  --> src/mdtest_snippet.py:26:1
   |
26 | print("", "foo", sep="")
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove empty string and separator
   |
25 | # snapshot: print-empty-string
   - print("", "foo", sep="")
26 + print("foo")
27 | # snapshot: print-empty-string
   |


error[FURB105]: Unnecessary empty string and separator passed to `print`
  --> src/mdtest_snippet.py:28:1
   |
28 | print("foo", "", sep="")
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove empty string and separator
   |
27 | # snapshot: print-empty-string
   - print("foo", "", sep="")
28 + print("foo")
29 | # snapshot: print-empty-string
   |


error[FURB105]: Unnecessary empty string passed to `print`
  --> src/mdtest_snippet.py:30:1
   |
30 | print("foo", "", "bar", sep="")
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove empty string
   |
29 | # snapshot: print-empty-string
   - print("foo", "", "bar", sep="")
30 + print("foo", "bar", sep="")
31 | print("", *args)
   |


error[FURB105]: Unnecessary empty string passed to `print`
  --> src/mdtest_snippet.py:33:1
   |
33 | print("", *args, sep="")
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Remove empty string
   |
32 | # snapshot: print-empty-string
   - print("", *args, sep="")
33 + print(*args, sep="")
34 | # snapshot: print-empty-string
   |


error[FURB105]: Unnecessary empty string passed to `print`
  --> src/mdtest_snippet.py:35:1
   |
35 | print("", **kwargs)
   | ^^^^^^^^^^^^^^^^^^^
help: Remove empty string
   |
34 | # snapshot: print-empty-string
   - print("", **kwargs)
35 + print(**kwargs)
   |
```

<!-- fmt:on -->

## Empty f-strings

An empty f-string is handled like an empty ordinary string.

<!-- fmt:off -->

```py
# snapshot: print-empty-string
print(f"")
# error: [print-empty-string] "Unnecessary empty string and separator passed to `print`"
print(f"", sep=",")
# error: [print-empty-string] "Unnecessary empty string passed to `print`"
print(f"", end="bar")

```

```snapshot
error[FURB105]: Unnecessary empty string passed to `print`
 --> src/mdtest_snippet.py:2:1
  |
2 | print(f"")
  | ^^^^^^^^^^
help: Remove empty string
  |
1 | # snapshot: print-empty-string
  - print(f"")
2 + print()
3 | # error: [print-empty-string] "Unnecessary empty string and separator passed to `print`"
  |
```

<!-- fmt:on -->

## Separator evaluation

Removing a separator expression that might have effects or might be invalid is unsafe. A literal
`None` separator is valid and can be removed safely when only one item is printed.

<!-- fmt:off -->

```py
# snapshot: print-empty-string
print(sep=print(1))
# snapshot: print-empty-string
print(1, sep=None)

def p(sep):
    # snapshot: print-empty-string
    print(1, sep=sep)

```

```snapshot
error[FURB105]: Unnecessary separator passed to `print`
 --> src/mdtest_snippet.py:2:1
  |
2 | print(sep=print(1))
  | ^^^^^^^^^^^^^^^^^^^
help: Remove separator
  |
1 | # snapshot: print-empty-string
  - print(sep=print(1))
2 + print()
3 | # snapshot: print-empty-string
  |
note: This is an unsafe fix and may change runtime behavior


error[FURB105]: Unnecessary separator passed to `print`
 --> src/mdtest_snippet.py:4:1
  |
4 | print(1, sep=None)
  | ^^^^^^^^^^^^^^^^^^
help: Remove separator
  |
3 | # snapshot: print-empty-string
  - print(1, sep=None)
4 + print(1)
5 |
  |


error[FURB105]: Unnecessary separator passed to `print`
 --> src/mdtest_snippet.py:8:5
  |
8 |     print(1, sep=sep)
  |     ^^^^^^^^^^^^^^^^^
help: Remove separator
  |
7 |     # snapshot: print-empty-string
  -     print(1, sep=sep)
8 +     print(1)
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Escaped separator

An escaped tab literal is also a redundant separator when no items are printed.

<!-- fmt:off -->

```py
# error: [print-empty-string] "Unnecessary separator passed to `print`"
print(sep="\t")

```

<!-- fmt:on -->

## Calls that remain unchanged

A nonempty separator between multiple printed arguments, a nonempty f-string, and other calls
without a redundant argument are left unchanged.

<!-- fmt:off -->

```py
print()
print("foo")
print("", "")
print("", "foo")
print("foo", "")
print("", "", sep=",")
print("", "foo", sep=",")
print("foo", "", sep=",")
print("foo", "", "bar", "", sep=",")
print("", "", **kwargs)
print(*args, sep=",")
print(f"foo")

```

<!-- fmt:on -->

## Comments inside the call

Removing a comment with the empty string makes the fix unsafe.

<!-- fmt:off -->

```py
# snapshot: print-empty-string
print(
    # text
    ""
)

```

```snapshot
error[FURB105]: Unnecessary empty string passed to `print`
 --> src/mdtest_snippet.py:2:1
  |
2 | / print(
3 | |     # text
4 | |     ""
5 | | )
  | |_^
help: Remove empty string
  |
1 | # snapshot: print-empty-string
  - print(
  -     # text
  -     ""
  - )
2 + print()
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
