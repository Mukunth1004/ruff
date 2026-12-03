# `slice-to-remove-prefix-or-suffix` (`FURB188`)

```toml
target-version = "py315"
lint.select = ["FURB188"]
```

## Suffix and prefix removal

A matching `endswith` check followed by a slice can use `removesuffix`. The same rewrite applies
to a conditional expression and to an amount computed with `len`.

<!-- fmt:off -->

```py
def remove_extension_via_slice(filename: str) -> str:
    # snapshot: slice-to-remove-prefix-or-suffix
    if filename.endswith(".txt"):
        filename = filename[:-4]

    return filename

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
 --> src/mdtest_snippet.py:3:5
  |
3 | /     if filename.endswith(".txt"):
4 | |         filename = filename[:-4]
  | |________________________________^
help: Use removesuffix instead of assignment conditional upon endswith.
  |
2 |     # snapshot: slice-to-remove-prefix-or-suffix
  -     if filename.endswith(".txt"):
  -         filename = filename[:-4]
3 +     filename = filename.removesuffix(".txt")
4 |
  |
```

```py
def remove_extension_via_slice_len(filename: str, extension: str) -> str:
    # snapshot: slice-to-remove-prefix-or-suffix
    if filename.endswith(extension):
        filename = filename[:-len(extension)]

    return filename

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:10:5
   |
10 | /     if filename.endswith(extension):
11 | |         filename = filename[:-len(extension)]
   | |_____________________________________________^
help: Use removesuffix instead of assignment conditional upon endswith.
   |
9  |     # snapshot: slice-to-remove-prefix-or-suffix
   -     if filename.endswith(extension):
   -         filename = filename[:-len(extension)]
10 +     filename = filename.removesuffix(extension)
11 |
   |
```

```py
def remove_extension_via_ternary(filename: str) -> str:
    # snapshot: slice-to-remove-prefix-or-suffix
    return filename[:-4] if filename.endswith(".txt") else filename

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:17:12
   |
17 |     return filename[:-4] if filename.endswith(".txt") else filename
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use removesuffix instead of ternary expression conditional upon endswith.
   |
16 |     # snapshot: slice-to-remove-prefix-or-suffix
   -     return filename[:-4] if filename.endswith(".txt") else filename
17 +     return filename.removesuffix(".txt")
18 |
   |
```

```py
def remove_extension_via_ternary_with_len(filename: str, extension: str) -> str:
    # snapshot: slice-to-remove-prefix-or-suffix
    return filename[:-len(extension)] if filename.endswith(extension) else filename

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:21:12
   |
21 |     return filename[:-len(extension)] if filename.endswith(extension) else filename
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use removesuffix instead of ternary expression conditional upon endswith.
   |
20 |     # snapshot: slice-to-remove-prefix-or-suffix
   -     return filename[:-len(extension)] if filename.endswith(extension) else filename
21 +     return filename.removesuffix(extension)
22 |
   |
```

<!-- fmt:on -->

The corresponding `startswith` patterns use `removeprefix`.

<!-- fmt:off -->

```py
def remove_prefix(filename: str) -> str:
    # snapshot: slice-to-remove-prefix-or-suffix
    return filename[4:] if filename.startswith("abc-") else filename

```

```snapshot
error[FURB188]: Prefer `str.removeprefix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:25:12
   |
25 |     return filename[4:] if filename.startswith("abc-") else filename
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use removeprefix instead of ternary expression conditional upon startswith.
   |
24 |     # snapshot: slice-to-remove-prefix-or-suffix
   -     return filename[4:] if filename.startswith("abc-") else filename
25 +     return filename.removeprefix("abc-")
26 |
   |
```

```py
def remove_prefix_via_len(filename: str, prefix: str) -> str:
    # snapshot: slice-to-remove-prefix-or-suffix
    return filename[len(prefix):] if filename.startswith(prefix) else filename

```

```snapshot
error[FURB188]: Prefer `str.removeprefix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:29:12
   |
29 |     return filename[len(prefix):] if filename.startswith(prefix) else filename
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use removeprefix instead of ternary expression conditional upon startswith.
   |
28 |     # snapshot: slice-to-remove-prefix-or-suffix
   -     return filename[len(prefix):] if filename.startswith(prefix) else filename
29 +     return filename.removeprefix(prefix)
   |
```

<!-- fmt:on -->

## Patterns that remain unchanged

A mismatched slice length or receiver, a different assignment target, extra statements, `elif`, or
`else` prevents the rewrite.

<!-- fmt:off -->

```py
def remove_extension_with_mismatched_len(filename: str) -> str:
    if filename.endswith(".txt"):
        filename = filename[:3]

    return filename


def remove_extension_assign_to_different_var(filename: str) -> str:
    if filename.endswith(".txt"):
        other_var = filename[:-4]

    return filename


def remove_extension_with_multiple_stmts(filename: str) -> str:
    if filename.endswith(".txt"):
        print("do some work")

        filename = filename[:-4]

    if filename.endswith(".txt"):
        filename = filename[:-4]

        print("do some work")

    return filename


def remove_extension_from_unrelated_var(filename: str) -> str:
    xyz = "abc.txt"

    if filename.endswith(".txt"):
        filename = xyz[:-4]

    return filename

```

```py
def remove_extension_in_elif(filename: str) -> str:
    if filename:
        pass

    elif filename.endswith(".txt"):
        filename = filename[:-4]

    return filename


def remove_extension_in_multiple_elif(filename: str) -> str:
    if filename:
        pass

    elif filename:
        pass

    elif filename.endswith(".txt"):
        filename = filename[:-4]

    return filename


def remove_extension_in_if_with_else(filename: str) -> str:
    if filename.endswith(".txt"):
        filename = filename[:-4]

    else:
        pass

    return filename

```

```py
def remove_extension_ternary_name_mismatch(filename: str):
    xyz = ""

    _ = xyz[:-4] if filename.endswith(".txt") else filename
    _ = filename[:-4] if xyz.endswith(".txt") else filename
    _ = filename[:-4] if filename.endswith(".txt") else xyz


def remove_extension_slice_amount_mismatch(filename: str) -> None:
    extension = ".txt"

    _ = filename[:-1] if filename.endswith(".txt") else filename
    _ = filename[:-1] if filename.endswith(extension) else filename
    _ = filename[:-len("")] if filename.endswith(extension) else filename


def remove_prefix_size_mismatch(filename: str) -> str:
    return filename[3:] if filename.startswith("abc-") else filename


def remove_prefix_name_mismatch(filename: str) -> None:
    xyz = ""

    _ = xyz[4:] if filename.startswith("abc-") else filename
    _ = filename[4:] if xyz.startswith("abc-") else filename
    _ = filename[4:] if filename.startswith("abc-") else xyz

```

<!-- fmt:on -->

## Equivalent receivers and slice steps

Qualified receivers, concatenated string literals, and a directly imported alias for builtin `len`
are recognized.

<!-- fmt:off -->

```py
def remove_suffix_multiple_attribute_expr() -> None:
    import foo.bar

    SUFFIX = "suffix"

    # snapshot: slice-to-remove-prefix-or-suffix
    x = foo.bar.baz[:-len(SUFFIX)] if foo.bar.baz.endswith(SUFFIX) else foo.bar.baz

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
 --> src/mdtest_snippet.py:7:9
  |
7 |     x = foo.bar.baz[:-len(SUFFIX)] if foo.bar.baz.endswith(SUFFIX) else foo.bar.baz
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use removesuffix instead of ternary expression conditional upon endswith.
  |
6 |     # snapshot: slice-to-remove-prefix-or-suffix
  -     x = foo.bar.baz[:-len(SUFFIX)] if foo.bar.baz.endswith(SUFFIX) else foo.bar.baz
7 +     x = foo.bar.baz.removesuffix(SUFFIX)
8 |
  |
```

```py
def remove_prefix_comparable_literal_expr() -> None:
    # snapshot: slice-to-remove-prefix-or-suffix
    return ("abc" "def")[3:] if ("abc" "def").startswith("abc") else "abc" "def"

```

```snapshot
error[FURB188]: Prefer `str.removeprefix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:11:12
   |
11 |     return ("abc" "def")[3:] if ("abc" "def").startswith("abc") else "abc" "def"
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use removeprefix instead of ternary expression conditional upon startswith.
   |
10 |     # snapshot: slice-to-remove-prefix-or-suffix
   -     return ("abc" "def")[3:] if ("abc" "def").startswith("abc") else "abc" "def"
11 +     return "abc" "def".removeprefix("abc")
12 |
   |
```

```py
def shadow_builtins(filename: str, extension: str) -> None:
    from builtins import len as builtins_len

    # snapshot: slice-to-remove-prefix-or-suffix
    return filename[:-builtins_len(extension)] if filename.endswith(extension) else filename

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:17:12
   |
17 |     return filename[:-builtins_len(extension)] if filename.endswith(extension) else filename
   |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use removesuffix instead of ternary expression conditional upon endswith.
   |
16 |     # snapshot: slice-to-remove-prefix-or-suffix
   -     return filename[:-builtins_len(extension)] if filename.endswith(extension) else filename
17 +     return filename.removesuffix(extension)
18 |
   |
```

<!-- fmt:on -->

A slice step of `1`, `True`, or `None` also removes the prefix; another step does not.

<!-- fmt:off -->

```py
def okay_steps():
    text = "!x!y!z"
    # snapshot: slice-to-remove-prefix-or-suffix
    if text.startswith("!"):
        text = text[1::1]
    # error: [slice-to-remove-prefix-or-suffix] "Prefer `str.removeprefix()` over conditionally replacing with slice."
    if text.startswith("!"):
        text = text[1::True]
    # error: [slice-to-remove-prefix-or-suffix] "Prefer `str.removeprefix()` over conditionally replacing with slice."
    if text.startswith("!"):
        text = text[1::None]
    print(text)

```

```snapshot
error[FURB188]: Prefer `str.removeprefix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:22:5
   |
22 | /     if text.startswith("!"):
23 | |         text = text[1::1]
   | |_________________________^
help: Use removeprefix instead of assignment conditional upon startswith.
   |
21 |     # snapshot: slice-to-remove-prefix-or-suffix
   -     if text.startswith("!"):
   -         text = text[1::1]
22 +     text = text.removeprefix("!")
23 |     # error: [slice-to-remove-prefix-or-suffix] "Prefer `str.removeprefix()` over conditionally replacing with slice."
   |
```

```py
def ignore_step():
    text = "!x!y!z"
    if text.startswith("!"):
        text = text[1::2]
    print(text)

```

<!-- fmt:on -->

## Unicode character lengths

The slice length is measured in characters. Slicing two characters after a one-character Unicode
prefix is not equivalent, while slicing one character is.

<!-- fmt:off -->

```py
def handle_unicode():
    text = "řetězec"
    if text.startswith("ř"): 
        text = text[2:]

    text = "řetězec"
    # snapshot: slice-to-remove-prefix-or-suffix
    if text.startswith("ř"): 
        text = text[1:]

```

```snapshot
error[FURB188]: Prefer `str.removeprefix()` over conditionally replacing with slice.
 --> src/mdtest_snippet.py:8:5
  |
8 | /     if text.startswith("ř"): 
9 | |         text = text[1:]
  | |_______________________^
help: Use removeprefix instead of assignment conditional upon startswith.
  |
7 |     # snapshot: slice-to-remove-prefix-or-suffix
  -     if text.startswith("ř"): 
  -         text = text[1:]
8 +     text = text.removeprefix("ř")
  |
```

<!-- fmt:on -->

## Length expressions and comments

Whitespace around a negated `len` call does not prevent suffix removal. See [the length-expression
regression](https://github.com/astral-sh/ruff/issues/16231).

<!-- fmt:off -->

```py
def func():
    a = "sjdfaskldjfakljklfoo"
    # snapshot: slice-to-remove-prefix-or-suffix
    if a.endswith("foo"):
        a = a[: -len("foo")]
    print(a)

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
 --> src/mdtest_snippet.py:4:5
  |
4 | /     if a.endswith("foo"):
5 | |         a = a[: -len("foo")]
  | |____________________________^
help: Use removesuffix instead of assignment conditional upon endswith.
  |
3 |     # snapshot: slice-to-remove-prefix-or-suffix
  -     if a.endswith("foo"):
  -         a = a[: -len("foo")]
4 +     a = a.removesuffix("foo")
5 |     print(a)
  |
```

<!-- fmt:on -->

A multiline conditional expression is also rewritten, but deleting its comments makes the fix
unsafe.

<!-- fmt:off -->

```py
def example(filename: str, text: str):
    filename = (
        # snapshot: slice-to-remove-prefix-or-suffix
        filename[:-4]  # text
        if filename.endswith(".txt")  # text
        else filename
    )

```

```snapshot
error[FURB188]: Prefer `str.removesuffix()` over conditionally replacing with slice.
  --> src/mdtest_snippet.py:11:9
   |
11 | /         filename[:-4]  # text
12 | |         if filename.endswith(".txt")  # text
13 | |         else filename
   | |_____________________^
help: Use removesuffix instead of ternary expression conditional upon endswith.
   |
10 |         # snapshot: slice-to-remove-prefix-or-suffix
   -         filename[:-4]  # text
   -         if filename.endswith(".txt")  # text
   -         else filename
11 +         filename.removesuffix(".txt")
12 |     )
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
