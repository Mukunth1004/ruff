# `if-else-block-instead-of-dict-lookup` (`SIM116`)

```toml
target-version = "py315"
lint.select = ["SIM116"]
```

## Consecutive literal branches

At least three consecutive equality checks of the same value can be expressed as a dictionary
lookup when their branches return literal values.

<!-- fmt:off -->

```py
def foo():
    a = "hello"

    # snapshot: if-else-block-instead-of-dict-lookup
    if a == "foo":
        return "bar"
    elif a == "bar":
        return "baz"
    elif a == "boo":
        return "ooh"
    else:
        return 42

```

```snapshot
error[SIM116]: Use a dictionary instead of consecutive `if` statements
  --> src/mdtest_snippet.py:5:5
   |
 5 | /     if a == "foo":
 6 | |         return "bar"
 7 | |     elif a == "bar":
 8 | |         return "baz"
 9 | |     elif a == "boo":
10 | |         return "ooh"
11 | |     else:
12 | |         return 42
   | |_________________^
```

<!-- fmt:on -->

The rule also reports tuple return values, with or without a final `else` branch.

<!-- fmt:off -->

```py
    # snapshot: if-else-block-instead-of-dict-lookup
    if a == 1:
        return (1, 2, 3)
    elif a == 2:
        return (4, 5, 6)
    elif a == 3:
        return (7, 8, 9)
    else:
        return (10, 11, 12)

    # snapshot: if-else-block-instead-of-dict-lookup
    if a == 1:
        return (1, 2, 3)
    elif a == 2:
        return (4, 5, 6)
    elif a == 3:
        return (7, 8, 9)

```

```snapshot
error[SIM116]: Use a dictionary instead of consecutive `if` statements
  --> src/mdtest_snippet.py:15:5
   |
15 | /     if a == 1:
16 | |         return (1, 2, 3)
17 | |     elif a == 2:
18 | |         return (4, 5, 6)
19 | |     elif a == 3:
20 | |         return (7, 8, 9)
21 | |     else:
22 | |         return (10, 11, 12)
   | |___________________________^


error[SIM116]: Use a dictionary instead of consecutive `if` statements
  --> src/mdtest_snippet.py:25:5
   |
25 | /     if a == 1:
26 | |         return (1, 2, 3)
27 | |     elif a == 2:
28 | |         return (4, 5, 6)
29 | |     elif a == 3:
30 | |         return (7, 8, 9)
   | |________________________^
```

<!-- fmt:on -->

The rule recognizes string keys with different quoting styles and byte-string keys.

<!-- fmt:off -->

```py
    # snapshot: if-else-block-instead-of-dict-lookup
    if a == "hello 'sir'":
        return (1, 2, 3)
    elif a == 'goodbye "mam"':
        return (4, 5, 6)
    elif a == """Fairwell 'mister'""":
        return (7, 8, 9)
    else:
        return (10, 11, 12)

    # snapshot: if-else-block-instead-of-dict-lookup
    if a == b"one":
        return 1
    elif a == b"two":
        return 2
    elif a == b"three":
        return 3

```

```snapshot
error[SIM116]: Use a dictionary instead of consecutive `if` statements
  --> src/mdtest_snippet.py:33:5
   |
33 | /     if a == "hello 'sir'":
34 | |         return (1, 2, 3)
35 | |     elif a == 'goodbye "mam"':
36 | |         return (4, 5, 6)
37 | |     elif a == """Fairwell 'mister'""":
38 | |         return (7, 8, 9)
39 | |     else:
40 | |         return (10, 11, 12)
   | |___________________________^


error[SIM116]: Use a dictionary instead of consecutive `if` statements
  --> src/mdtest_snippet.py:43:5
   |
43 | /     if a == b"one":
44 | |         return 1
45 | |     elif a == b"two":
46 | |         return 2
47 | |     elif a == b"three":
48 | |         return 3
   | |________________^
```

<!-- fmt:on -->

A tuple value can itself contain string literals with different quote characters.

<!-- fmt:off -->

```py
    # snapshot: if-else-block-instead-of-dict-lookup
    if a == "hello 'sir'":
        return ("hello'", 'hi"', 3)
    elif a == 'goodbye "mam"':
        return (4, 5, 6)
    elif a == """Fairwell 'mister'""":
        return (7, 8, 9)
    else:
        return (10, 11, 12)

```

```snapshot
error[SIM116]: Use a dictionary instead of consecutive `if` statements
  --> src/mdtest_snippet.py:51:5
   |
51 | /     if a == "hello 'sir'":
52 | |         return ("hello'", 'hi"', 3)
53 | |     elif a == 'goodbye "mam"':
54 | |         return (4, 5, 6)
55 | |     elif a == """Fairwell 'mister'""":
56 | |         return (7, 8, 9)
57 | |     else:
58 | |         return (10, 11, 12)
   | |___________________________^
```

<!-- fmt:on -->

A call in a return value or a comparison against a different name prevents the suggestion.

<!-- fmt:off -->

```py
    # OK
    if a == "foo":
        return "bar"
    elif a == "bar":
        return baz()
    elif a == "boo":
        return "ooh"
    else:
        return 42

    # OK
    if a == b"one":
        return 1
    elif b == b"two":
        return 2
    elif a == b"three":
        return 3

```

<!-- fmt:on -->

The chain may have more than three matching branches.

<!-- fmt:off -->

```py
    # snapshot: if-else-block-instead-of-dict-lookup
    if func_name == "create":
        return "A"
    elif func_name == "modify":
        return "M"
    elif func_name == "remove":
        return "D"
    elif func_name == "move":
        return "MV"

```

```snapshot
error[SIM116]: Use a dictionary instead of consecutive `if` statements
  --> src/mdtest_snippet.py:79:5
   |
79 | /     if func_name == "create":
80 | |         return "A"
81 | |     elif func_name == "modify":
82 | |         return "M"
83 | |     elif func_name == "remove":
84 | |         return "D"
85 | |     elif func_name == "move":
86 | |         return "MV"
   | |___________________^
```

<!-- fmt:on -->

An `else` branch that raises instead of returning a literal is not reported.

<!-- fmt:off -->

```py
    # OK
    def no_return_in_else(platform):
        if platform == "linux":
            return "auditwheel repair -w {dest_dir} {wheel}"
        elif platform == "macos":
            return "delocate-wheel --require-archs {delocate_archs} -w {dest_dir} -v {wheel}"
        elif platform == "windows":
            return ""
        else:
            msg = f"Unknown platform: {platform!r}"
            raise ValueError(msg)

```

<!-- fmt:on -->
