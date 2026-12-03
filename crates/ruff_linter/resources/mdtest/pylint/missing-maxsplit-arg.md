# `missing-maxsplit-arg` (`PLC0207`)

```toml
target-version = "py315"
lint.select = ["PLC0207"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Splitting only one field

<!-- fmt:off -->

The following examples use a string binding, a string subclass, and a class with a string attribute.

```py
SEQ = "1,2,3"

class Foo(str):
    class_str = "1,2,3"

    def split(self, sep=None, maxsplit=-1) -> list[str]:
        return super().split(sep, maxsplit)

class Bar():
    split = "1,2,3"

```

When only the first or last split field is used, Ruff offers a fix that limits the number of splits
and selects the appropriate splitting direction.

```py
# snapshot: missing-maxsplit-arg
"1,2,3".split(",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".split(",")[-1]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".rsplit(",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".rsplit(",")[-1]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:13:1
   |
13 | "1,2,3".split(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
12 | # snapshot: missing-maxsplit-arg
   - "1,2,3".split(",")[0]  # [missing-maxsplit-arg]
13 + "1,2,3".split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
14 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:15:1
   |
15 | "1,2,3".split(",")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.rsplit()` and pass `maxsplit=1`
   |
14 | # snapshot: missing-maxsplit-arg
   - "1,2,3".split(",")[-1]  # [missing-maxsplit-arg]
15 + "1,2,3".rsplit(",", maxsplit=1)[-1]  # [missing-maxsplit-arg]
16 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:17:1
   |
17 | "1,2,3".rsplit(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.split()` and pass `maxsplit=1`
   |
16 | # snapshot: missing-maxsplit-arg
   - "1,2,3".rsplit(",")[0]  # [missing-maxsplit-arg]
17 + "1,2,3".split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
18 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:19:1
   |
19 | "1,2,3".rsplit(",")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.rsplit()`
   |
18 | # snapshot: missing-maxsplit-arg
   - "1,2,3".rsplit(",")[-1]  # [missing-maxsplit-arg]
19 + "1,2,3".rsplit(",", maxsplit=1)[-1]  # [missing-maxsplit-arg]
20 |
   |
```

The same transformation applies to a variable known to contain a string.

```py
# snapshot: missing-maxsplit-arg
SEQ.split(",")[0]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
SEQ.split(",")[-1]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
SEQ.rsplit(",")[0]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
SEQ.rsplit(",")[-1]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:22:1
   |
22 | SEQ.split(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
21 | # snapshot: missing-maxsplit-arg
   - SEQ.split(",")[0]  # [missing-maxsplit-arg]
22 + SEQ.split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
23 | # error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
   |
```

A known string class attribute is handled too.

```py
# snapshot: missing-maxsplit-arg
Foo.class_str.split(",")[0]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
Foo.class_str.split(",")[-1]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
Foo.class_str.rsplit(",")[0]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
Foo.class_str.rsplit(",")[-1]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:31:1
   |
31 | Foo.class_str.split(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
30 | # snapshot: missing-maxsplit-arg
   - Foo.class_str.split(",")[0]  # [missing-maxsplit-arg]
31 + Foo.class_str.split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
32 | # error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
   |
```

String slices and nested slices retain their receiver expressions.

```py
# snapshot: missing-maxsplit-arg
"1,2,3"[::-1].split(",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3"[::-1][::-1].split(",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
SEQ[:3].split(",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
Foo.class_str[1:3].split(",")[-1]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
"1,2,3"[::-1].rsplit(",")[0]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
SEQ[:3].rsplit(",")[0]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
Foo.class_str[1:3].rsplit(",")[-1]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:40:1
   |
40 | "1,2,3"[::-1].split(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
39 | # snapshot: missing-maxsplit-arg
   - "1,2,3"[::-1].split(",")[0]  # [missing-maxsplit-arg]
40 + "1,2,3"[::-1].split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
41 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:42:1
   |
42 | "1,2,3"[::-1][::-1].split(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
41 | # snapshot: missing-maxsplit-arg
   - "1,2,3"[::-1][::-1].split(",")[0]  # [missing-maxsplit-arg]
42 + "1,2,3"[::-1][::-1].split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
43 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:44:1
   |
44 | SEQ[:3].split(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
43 | # snapshot: missing-maxsplit-arg
   - SEQ[:3].split(",")[0]  # [missing-maxsplit-arg]
44 + SEQ[:3].split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
45 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:46:1
   |
46 | Foo.class_str[1:3].split(",")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.rsplit()` and pass `maxsplit=1`
   |
45 | # snapshot: missing-maxsplit-arg
   - Foo.class_str[1:3].split(",")[-1]  # [missing-maxsplit-arg]
46 + Foo.class_str[1:3].rsplit(",", maxsplit=1)[-1]  # [missing-maxsplit-arg]
47 | # error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
   |
```

The separator can be supplied by keyword.

```py
# snapshot: missing-maxsplit-arg
"1,2,3".split(sep=",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".split(sep=",")[-1]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".rsplit(sep=",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".rsplit(sep=",")[-1]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:55:1
   |
55 | "1,2,3".split(sep=",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
54 | # snapshot: missing-maxsplit-arg
   - "1,2,3".split(sep=",")[0]  # [missing-maxsplit-arg]
55 + "1,2,3".split(maxsplit=1, sep=",")[0]  # [missing-maxsplit-arg]
56 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:57:1
   |
57 | "1,2,3".split(sep=",")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.rsplit()` and pass `maxsplit=1`
   |
56 | # snapshot: missing-maxsplit-arg
   - "1,2,3".split(sep=",")[-1]  # [missing-maxsplit-arg]
57 + "1,2,3".rsplit(maxsplit=1, sep=",")[-1]  # [missing-maxsplit-arg]
58 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:59:1
   |
59 | "1,2,3".rsplit(sep=",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.split()` and pass `maxsplit=1`
   |
58 | # snapshot: missing-maxsplit-arg
   - "1,2,3".rsplit(sep=",")[0]  # [missing-maxsplit-arg]
59 + "1,2,3".split(maxsplit=1, sep=",")[0]  # [missing-maxsplit-arg]
60 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:61:1
   |
61 | "1,2,3".rsplit(sep=",")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.rsplit()`
   |
60 | # snapshot: missing-maxsplit-arg
   - "1,2,3".rsplit(sep=",")[-1]  # [missing-maxsplit-arg]
61 + "1,2,3".rsplit(maxsplit=1, sep=",")[-1]  # [missing-maxsplit-arg]
62 |
   |
```

Escaped separators and separators containing the method name are preserved.

```py
# snapshot: missing-maxsplit-arg
"1,2,3".split("\n")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".split("split")[-1]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
"1,2,3".rsplit("rsplit")[0]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:64:1
   |
64 | "1,2,3".split("\n")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
63 | # snapshot: missing-maxsplit-arg
   - "1,2,3".split("\n")[0]  # [missing-maxsplit-arg]
64 + "1,2,3".split("\n", maxsplit=1)[0]  # [missing-maxsplit-arg]
65 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:66:1
   |
66 | "1,2,3".split("split")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.rsplit()` and pass `maxsplit=1`
   |
65 | # snapshot: missing-maxsplit-arg
   - "1,2,3".split("split")[-1]  # [missing-maxsplit-arg]
66 + "1,2,3".rsplit("split", maxsplit=1)[-1]  # [missing-maxsplit-arg]
67 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:68:1
   |
68 | "1,2,3".rsplit("rsplit")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.split()` and pass `maxsplit=1`
   |
67 | # snapshot: missing-maxsplit-arg
   - "1,2,3".rsplit("rsplit")[0]  # [missing-maxsplit-arg]
68 + "1,2,3".split("rsplit", maxsplit=1)[0]  # [missing-maxsplit-arg]
69 |
   |
```

An attribute named `split` can itself hold a string, whose split calls are still recognized.

```py
# snapshot: missing-maxsplit-arg
Bar.split.split(",")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
Bar.split.split(",")[-1]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
Bar.split.rsplit(",")[0]  # [missing-maxsplit-arg]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
Bar.split.rsplit(",")[-1]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:71:1
   |
71 | Bar.split.split(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
70 | # snapshot: missing-maxsplit-arg
   - Bar.split.split(",")[0]  # [missing-maxsplit-arg]
71 + Bar.split.split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
72 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:73:1
   |
73 | Bar.split.split(",")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.rsplit()` and pass `maxsplit=1`
   |
72 | # snapshot: missing-maxsplit-arg
   - Bar.split.split(",")[-1]  # [missing-maxsplit-arg]
73 + Bar.split.rsplit(",", maxsplit=1)[-1]  # [missing-maxsplit-arg]
74 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:75:1
   |
75 | Bar.split.rsplit(",")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.split()` and pass `maxsplit=1`
   |
74 | # snapshot: missing-maxsplit-arg
   - Bar.split.rsplit(",")[0]  # [missing-maxsplit-arg]
75 + Bar.split.split(",", maxsplit=1)[0]  # [missing-maxsplit-arg]
76 | # error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
   |
```

An unpacked dictionary literal can supply the separator. Ruff marks the fix unsafe because the
argument is unpacked.

```py
# snapshot: missing-maxsplit-arg
"1,2,3".split(**{"sep": ","})[0]  # [missing-maxsplit-arg]

```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:80:1
   |
80 | "1,2,3".split(**{"sep": ","})[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
79 | # snapshot: missing-maxsplit-arg
   - "1,2,3".split(**{"sep": ","})[0]  # [missing-maxsplit-arg]
80 + "1,2,3".split(maxsplit=1, **{"sep": ","})[0]  # [missing-maxsplit-arg]
81 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Each eligible access in a chain is reported independently, including overlapping fixes.

```py
# snapshot: missing-maxsplit-arg
# snapshot: missing-maxsplit-arg
SEQ.split("(")[0].split("[")[0]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
# snapshot: missing-maxsplit-arg
SEQ.split("(")[0].split("[")[-1]  # [missing-maxsplit-arg]
# snapshot: missing-maxsplit-arg
# snapshot: missing-maxsplit-arg
# snapshot: missing-maxsplit-arg
SEQ.split("(")[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]


```

```snapshot
error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:84:1
   |
84 | SEQ.split("(")[0].split("[")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
83 | # snapshot: missing-maxsplit-arg
   - SEQ.split("(")[0].split("[")[0]  # [missing-maxsplit-arg]
84 + SEQ.split("(", maxsplit=1)[0].split("[")[0]  # [missing-maxsplit-arg]
85 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:84:1
   |
84 | SEQ.split("(")[0].split("[")[0]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
83 | # snapshot: missing-maxsplit-arg
   - SEQ.split("(")[0].split("[")[0]  # [missing-maxsplit-arg]
84 + SEQ.split("(")[0].split("[", maxsplit=1)[0]  # [missing-maxsplit-arg]
85 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:87:1
   |
87 | SEQ.split("(")[0].split("[")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
86 | # snapshot: missing-maxsplit-arg
   - SEQ.split("(")[0].split("[")[-1]  # [missing-maxsplit-arg]
87 + SEQ.split("(", maxsplit=1)[0].split("[")[-1]  # [missing-maxsplit-arg]
88 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:87:1
   |
87 | SEQ.split("(")[0].split("[")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.rsplit()` and pass `maxsplit=1`
   |
86 | # snapshot: missing-maxsplit-arg
   - SEQ.split("(")[0].split("[")[-1]  # [missing-maxsplit-arg]
87 + SEQ.split("(")[0].rsplit("[", maxsplit=1)[-1]  # [missing-maxsplit-arg]
88 | # snapshot: missing-maxsplit-arg
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:91:1
   |
91 | SEQ.split("(")[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
90 | # snapshot: missing-maxsplit-arg
   - SEQ.split("(")[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]
91 + SEQ.split("(", maxsplit=1)[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]
92 |
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:91:1
   |
91 | SEQ.split("(")[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `str.rsplit()` and pass `maxsplit=1`
   |
90 | # snapshot: missing-maxsplit-arg
   - SEQ.split("(")[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]
91 + SEQ.split("(")[0].split("[")[0].rsplit(".", maxsplit=1)[-1]  # [missing-maxsplit-arg]
92 |
   |


error[PLC0207]: String is split more times than necessary
  --> src/mdtest_snippet.py:91:1
   |
91 | SEQ.split("(")[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
   |
90 | # snapshot: missing-maxsplit-arg
   - SEQ.split("(")[0].split("[")[0].split(".")[-1]  # [missing-maxsplit-arg]
91 + SEQ.split("(")[0].split("[", maxsplit=1)[0].split(".")[-1]  # [missing-maxsplit-arg]
92 |
   |
```

Indices other than the first and last are accepted, across literal, variable, attribute, sliced, and
keyword-separator forms.

```py
"1,2,3".split(",")[1]
"1,2,3".split(",")[-2]
"1,2,3".rsplit(",")[1]
"1,2,3".rsplit(",")[-2]

SEQ.split(",")[1]
SEQ.split(",")[-2]
SEQ.rsplit(",")[1]
SEQ.rsplit(",")[-2]

Foo.class_str.split(",")[1]
Foo.class_str.split(",")[-2]
Foo.class_str.rsplit(",")[1]
Foo.class_str.rsplit(",")[-2]

"1,2,3"[::-1].split(",")[1]
SEQ[:3].split(",")[1]
Foo.class_str[1:3].split(",")[-2]
"1,2,3"[::-1].rsplit(",")[1]
SEQ[:3].rsplit(",")[1]
Foo.class_str[1:3].rsplit(",")[-2]

"1,2,3".split(sep=",")[1]
"1,2,3".split(sep=",")[-2]
"1,2,3".rsplit(sep=",")[1]
"1,2,3".rsplit(sep=",")[-2]

```

An explicit `maxsplit` avoids the diagnostic.

```py
"1,2,3".split(sep=",", maxsplit=1)[-1]
"1,2,3".split(sep=",", maxsplit=1)[0]
"1,2,3".split(sep=",", maxsplit=2)[-1]
"1,2,3".split(sep=",", maxsplit=2)[0]
"1,2,3".split(sep=",", maxsplit=2)[1]

"1,2,3".rsplit(sep=",", maxsplit=1)[-1]
"1,2,3".rsplit(sep=",", maxsplit=1)[0]
"1,2,3".rsplit(sep=",", maxsplit=2)[-1]
"1,2,3".rsplit(sep=",", maxsplit=2)[0]
"1,2,3".rsplit(sep=",", maxsplit=2)[1]

```

A user-defined method, a list receiver, and plain attribute indexing are not rewritten.

```py
Foo("1,2,3").split(",")[0]
Foo("1,2,3").split(",")[-1]
Foo("1,2,3").rsplit(",")[0]
Foo("1,2,3").rsplit(",")[-1]

["1", "2", "3"][::-1].split(",")[0]

Bar.split[0]
Bar.split[-1]
Bar.split[0]
Bar.split[-1]

```

An unpacked dictionary literal containing `maxsplit` is recognized.

```py
"1,2,3".split(",", **{"maxsplit": 1})[0]
"1,2,3".split(**{"sep": ",", "maxsplit": 1})[0]


```

Ruff does not infer a variable index, even when the variable is assigned `0` or `-1`.

```py

result_index = 0
"1,2,3".split(",")[result_index]  # TODO: [missing-maxsplit-arg]
result_index = -1
"1,2,3".split(",")[result_index]  # TODO: [missing-maxsplit-arg]
result_index = 1
"1,2,3".split(",")[result_index]
result_index = -2
"1,2,3".split(",")[result_index]

```

A variable index modified inside a loop is likewise not reported.

```py

result_index = 0
for j in range(3):
    print(SEQ.split(",")[result_index])
    result_index = result_index + 1


```

A string returned by a user-defined method is not inferred here.

```py
class Baz():
    def __init__(self):
        self.my_str = "1,2,3"

    def get_string(self) -> str:
        return self.my_str

Baz().get_string().split(",")[0]  # TODO: [missing-maxsplit-arg]
Baz().get_string().split(",")[-1]  # TODO: [missing-maxsplit-arg]
Baz().get_string().split(",")[1]
Baz().get_string().split(",")[-2]

```

For unpacked dictionary variables, Ruff cannot determine whether `maxsplit` is already supplied.
These reported calls have unsafe fixes.

```py

kwargs_without_maxsplit = {"seq": ","}
# snapshot: missing-maxsplit-arg
"1,2,3".split(**kwargs_without_maxsplit)[0]  # TODO: [missing-maxsplit-arg]
kwargs_with_maxsplit = {"maxsplit": 1}
# snapshot: missing-maxsplit-arg
"1,2,3".split(",", **kwargs_with_maxsplit)[0]  # TODO: false positive
kwargs_with_maxsplit = {"sep": ",", "maxsplit": 1}
# snapshot: missing-maxsplit-arg
"1,2,3".split(**kwargs_with_maxsplit)[0]  # TODO: false positive

```

```snapshot
error[PLC0207]: String is split more times than necessary
   --> src/mdtest_snippet.py:181:1
    |
181 | "1,2,3".split(**kwargs_without_maxsplit)[0]  # TODO: [missing-maxsplit-arg]
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
    |
180 | # snapshot: missing-maxsplit-arg
    - "1,2,3".split(**kwargs_without_maxsplit)[0]  # TODO: [missing-maxsplit-arg]
181 + "1,2,3".split(maxsplit=1, **kwargs_without_maxsplit)[0]  # TODO: [missing-maxsplit-arg]
182 | kwargs_with_maxsplit = {"maxsplit": 1}
    |
note: This is an unsafe fix and may change runtime behavior


error[PLC0207]: String is split more times than necessary
   --> src/mdtest_snippet.py:184:1
    |
184 | "1,2,3".split(",", **kwargs_with_maxsplit)[0]  # TODO: false positive
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
    |
183 | # snapshot: missing-maxsplit-arg
    - "1,2,3".split(",", **kwargs_with_maxsplit)[0]  # TODO: false positive
184 + "1,2,3".split(",", maxsplit=1, **kwargs_with_maxsplit)[0]  # TODO: false positive
185 | kwargs_with_maxsplit = {"sep": ",", "maxsplit": 1}
    |
note: This is an unsafe fix and may change runtime behavior


error[PLC0207]: String is split more times than necessary
   --> src/mdtest_snippet.py:187:1
    |
187 | "1,2,3".split(**kwargs_with_maxsplit)[0]  # TODO: false positive
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
    |
186 | # snapshot: missing-maxsplit-arg
    - "1,2,3".split(**kwargs_with_maxsplit)[0]  # TODO: false positive
187 + "1,2,3".split(maxsplit=1, **kwargs_with_maxsplit)[0]  # TODO: false positive
188 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Unpacked positional arguments also receive unsafe fixes because their contents are unknown.

```py

# snapshot: missing-maxsplit-arg
"1,2,3".split(",", *[-1])[0]

args_list = [-1]
# error: 1 [missing-maxsplit-arg] "String is split more times than necessary"
"1,2,3".split(",", *args_list)[0]

```

```snapshot
error[PLC0207]: String is split more times than necessary
   --> src/mdtest_snippet.py:191:1
    |
191 | "1,2,3".split(",", *[-1])[0]
    | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Pass `maxsplit=1` into `str.split()`
    |
190 | # snapshot: missing-maxsplit-arg
    - "1,2,3".split(",", *[-1])[0]
191 + "1,2,3".split(",", *[-1], maxsplit=1)[0]
192 |
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
