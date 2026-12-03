# `dict-get-with-none-default` (`SIM910`)

```toml
target-version = "py315"
lint.select = ["SIM910"]
```

## Redundant None defaults

`dict.get` returns `None` by default. In ordinary calls without comments, an explicit `None`
default can be removed safely.

<!-- fmt:off -->

```py
# snapshot: dict-get-with-none-default
{}.get(key, None)

# snapshot: dict-get-with-none-default
{}.get("key", None)

# OK
{}.get(key)

# OK
{}.get("key")

# OK
{}.get(key, False)

# OK
{}.get("key", False)

```

```snapshot
error[SIM910]: Use `{}.get(key)` instead of `{}.get(key, None)`
 --> src/mdtest_snippet.py:2:1
  |
2 | {}.get(key, None)
  | ^^^^^^^^^^^^^^^^^
help: Replace `{}.get(key, None)` with `{}.get(key)`
  |
1 | # snapshot: dict-get-with-none-default
  - {}.get(key, None)
2 + {}.get(key)
3 |
  |


error[SIM910]: Use `{}.get("key")` instead of `{}.get("key", None)`
 --> src/mdtest_snippet.py:5:1
  |
5 | {}.get("key", None)
  | ^^^^^^^^^^^^^^^^^^^
help: Replace `{}.get("key", None)` with `{}.get("key")`
  |
4 | # snapshot: dict-get-with-none-default
  - {}.get("key", None)
5 + {}.get("key")
6 |
  |
```

<!-- fmt:on -->

The same simplification applies to assignment expressions, assignments, parenthesized literals,
and a variable bound to a dictionary.

<!-- fmt:off -->

```py
# snapshot: dict-get-with-none-default
if a := {}.get(key, None):
    pass

# snapshot: dict-get-with-none-default
a = {}.get(key, None)

# snapshot: dict-get-with-none-default
({}).get(key, None)

ages = {"Tom": 23, "Maria": 23, "Dog": 11}
# snapshot: dict-get-with-none-default
age = ages.get("Cat", None)

```

```snapshot
error[SIM910]: Use `{}.get(key)` instead of `{}.get(key, None)`
  --> src/mdtest_snippet.py:20:9
   |
20 | if a := {}.get(key, None):
   |         ^^^^^^^^^^^^^^^^^
help: Replace `{}.get(key, None)` with `{}.get(key)`
   |
19 | # snapshot: dict-get-with-none-default
   - if a := {}.get(key, None):
20 + if a := {}.get(key):
21 |     pass
   |


error[SIM910]: Use `{}.get(key)` instead of `{}.get(key, None)`
  --> src/mdtest_snippet.py:24:5
   |
24 | a = {}.get(key, None)
   |     ^^^^^^^^^^^^^^^^^
help: Replace `{}.get(key, None)` with `{}.get(key)`
   |
23 | # snapshot: dict-get-with-none-default
   - a = {}.get(key, None)
24 + a = {}.get(key)
25 |
   |


error[SIM910]: Use `({}).get(key)` instead of `({}).get(key, None)`
  --> src/mdtest_snippet.py:27:1
   |
27 | ({}).get(key, None)
   | ^^^^^^^^^^^^^^^^^^^
help: Replace `({}).get(key, None)` with `({}).get(key)`
   |
26 | # snapshot: dict-get-with-none-default
   - ({}).get(key, None)
27 + ({}).get(key)
28 |
   |


error[SIM910]: Use `ages.get("Cat")` instead of `ages.get("Cat", None)`
  --> src/mdtest_snippet.py:31:7
   |
31 | age = ages.get("Cat", None)
   |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace `ages.get("Cat", None)` with `ages.get("Cat")`
   |
30 | # snapshot: dict-get-with-none-default
   - age = ages.get("Cat", None)
31 + age = ages.get("Cat")
32 |
   |
```

<!-- fmt:on -->

Dictionary keyword arguments, annotated dictionary parameters, and a locally named `dict` are
recognized; lists and unknown object types are not
([#18777](https://github.com/astral-sh/ruff/issues/18777)).

<!-- fmt:off -->

```py
# OK
ages = ["Tom", "Maria", "Dog"]
age = ages.get("Cat", None)

def foo(**kwargs):
    # snapshot: dict-get-with-none-default
    a = kwargs.get('a', None)

def foo(some_dict: dict):
    # snapshot: dict-get-with-none-default
    a = some_dict.get('a', None)

# OK
def foo(some_other: object):
    a = some_other.get('a', None)

# OK
def foo(some_other):
    a = some_other.get('a', None)


def foo():
    dict = {"Tom": 23, "Maria": 23, "Dog": 11}
    # snapshot: dict-get-with-none-default
    age = dict.get("Cat", None)

```

```snapshot
error[SIM910]: Use `kwargs.get('a')` instead of `kwargs.get('a', None)`
  --> src/mdtest_snippet.py:39:9
   |
39 |     a = kwargs.get('a', None)
   |         ^^^^^^^^^^^^^^^^^^^^^
help: Replace `kwargs.get('a', None)` with `kwargs.get('a')`
   |
38 |     # snapshot: dict-get-with-none-default
   -     a = kwargs.get('a', None)
39 +     a = kwargs.get('a')
40 |
   |


error[SIM910]: Use `some_dict.get('a')` instead of `some_dict.get('a', None)`
  --> src/mdtest_snippet.py:43:9
   |
43 |     a = some_dict.get('a', None)
   |         ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `some_dict.get('a', None)` with `some_dict.get('a')`
   |
42 |     # snapshot: dict-get-with-none-default
   -     a = some_dict.get('a', None)
43 +     a = some_dict.get('a')
44 |
   |


error[SIM910]: Use `dict.get("Cat")` instead of `dict.get("Cat", None)`
  --> src/mdtest_snippet.py:57:11
   |
57 |     age = dict.get("Cat", None)
   |           ^^^^^^^^^^^^^^^^^^^^^
help: Replace `dict.get("Cat", None)` with `dict.get("Cat")`
   |
56 |     # snapshot: dict-get-with-none-default
   -     age = dict.get("Cat", None)
57 +     age = dict.get("Cat")
58 |
   |
```

<!-- fmt:on -->

The key can be a method call, attribute, conditional expression, or function call without changing
which argument is removed ([#20341](https://github.com/astral-sh/ruff/issues/20341)).

<!-- fmt:off -->

```py
ages = {"Tom": 23, "Maria": 23, "Dog": 11}
key_source = {"Thomas": "Tom"}
# snapshot: dict-get-with-none-default
age = ages.get(key_source.get("Thomas", "Tom"), None)

class Data:
    def __init__(self):
        self.name = "Tom"

data = Data()
ages = {"Tom": 23, "Maria": 23, "Dog": 11}
# snapshot: dict-get-with-none-default
age = ages.get(data.name, None)

ages = {"Tom": 23, "Maria": 23, "Dog": 11}
# snapshot: dict-get-with-none-default
age = ages.get("Tom" if True else "Maria", None)

def get_key():
    return "Tom"

ages = {"Tom": 23, "Maria": 23, "Dog": 11}
# snapshot: dict-get-with-none-default
age = ages.get(get_key(), None)

```

```snapshot
error[SIM910]: Use `ages.get(key_source.get("Thomas", "Tom"))` instead of `ages.get(key_source.get("Thomas", "Tom"), None)`
  --> src/mdtest_snippet.py:62:7
   |
62 | age = ages.get(key_source.get("Thomas", "Tom"), None)
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `ages.get(key_source.get("Thomas", "Tom"), None)` with `ages.get(key_source.get("Thomas", "Tom"))`
   |
61 | # snapshot: dict-get-with-none-default
   - age = ages.get(key_source.get("Thomas", "Tom"), None)
62 + age = ages.get(key_source.get("Thomas", "Tom"))
63 |
   |


error[SIM910]: Use `ages.get(data.name)` instead of `ages.get(data.name, None)`
  --> src/mdtest_snippet.py:71:7
   |
71 | age = ages.get(data.name, None)
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `ages.get(data.name, None)` with `ages.get(data.name)`
   |
70 | # snapshot: dict-get-with-none-default
   - age = ages.get(data.name, None)
71 + age = ages.get(data.name)
72 |
   |


error[SIM910]: Use `ages.get("Tom" if True else "Maria")` instead of `ages.get("Tom" if True else "Maria", None)`
  --> src/mdtest_snippet.py:75:7
   |
75 | age = ages.get("Tom" if True else "Maria", None)
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `ages.get("Tom" if True else "Maria", None)` with `ages.get("Tom" if True else "Maria")`
   |
74 | # snapshot: dict-get-with-none-default
   - age = ages.get("Tom" if True else "Maria", None)
75 + age = ages.get("Tom" if True else "Maria")
76 |
   |


error[SIM910]: Use `ages.get(get_key())` instead of `ages.get(get_key(), None)`
  --> src/mdtest_snippet.py:82:7
   |
82 | age = ages.get(get_key(), None)
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `ages.get(get_key(), None)` with `ages.get(get_key())`
   |
81 | # snapshot: dict-get-with-none-default
   - age = ages.get(get_key(), None)
82 + age = ages.get(get_key())
83 |
   |
```

<!-- fmt:on -->

An intervening comment is removed with the default argument, so that fix is unsafe.

<!-- fmt:off -->

```py
# snapshot: dict-get-with-none-default
age = ages.get(
    "Cat",
    # text
    None,
)

```

```snapshot
error[SIM910]: Use `dict.get()` without default value
  --> src/mdtest_snippet.py:85:7
   |
85 |   age = ages.get(
   |  _______^
86 | |     "Cat",
87 | |     # text
88 | |     None,
89 | | )
   | |_^
help: Remove default value
   |
84 | # snapshot: dict-get-with-none-default
   - age = ages.get(
   -     "Cat",
   -     # text
   -     None,
   - )
85 + age = ages.get("Cat")
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
