# `static-key-dict-comprehension` (`B035`)

```toml
target-version = "py315"
lint.select = ["B035"]
```

## Keys that depend on the iteration

A dictionary-comprehension key normally depends on a loop variable or on a name bound by its
condition. Other expressions that incorporate the loop variable are not static either.

<!-- fmt:off -->

```py
data = ["some", "Data"]
constant = 5

# OK
{value: value.upper() for value in data}
{value.lower(): value.upper() for value in data}
{v: v * v for v in range(10)}
{(0, "a", v): v * v for v in range(10)}  # Tuple with variable
{constant: value.upper() for value in data for constant in data}
{value.attribute: value.upper() for value in data for constant in data}
{constant[value]: value.upper() for value in data for constant in data}
{value[constant]: value.upper() for value in data for constant in data}
{local_id: token for token in tokens if (local_id := _extract_local_id(token)) is not None}
{key: kwargs.get(key) for key in kwargs.keys() if not params.get(key)}

```

<!-- fmt:on -->

Ruff reports keys that do not depend on the comprehension’s loop variables, including literals
and names unrelated to the iteration. It highlights the complete key, including compound,
attribute, and subscript expressions.

<!-- fmt:off -->

```py
# snapshot: static-key-dict-comprehension
{"key": value.upper() for value in data}
# snapshot: static-key-dict-comprehension
{True: value.upper() for value in data}
# snapshot: static-key-dict-comprehension
{0: value.upper() for value in data}
# snapshot: static-key-dict-comprehension
{(1, "a"): value.upper() for value in data}  # Constant tuple
# snapshot: static-key-dict-comprehension
{constant: value.upper() for value in data}
# snapshot: static-key-dict-comprehension
{constant + constant: value.upper() for value in data}
# snapshot: static-key-dict-comprehension
{constant.attribute: value.upper() for value in data}
# snapshot: static-key-dict-comprehension
{constant[0]: value.upper() for value in data}
# snapshot: static-key-dict-comprehension
{tokens: token for token in tokens}

```

```snapshot
error[B035]: Dictionary comprehension uses static key: `"key"`
  --> src/mdtest_snippet.py:17:2
   |
17 | {"key": value.upper() for value in data}
   |  ^^^^^


error[B035]: Dictionary comprehension uses static key: `True`
  --> src/mdtest_snippet.py:19:2
   |
19 | {True: value.upper() for value in data}
   |  ^^^^


error[B035]: Dictionary comprehension uses static key: `0`
  --> src/mdtest_snippet.py:21:2
   |
21 | {0: value.upper() for value in data}
   |  ^


error[B035]: Dictionary comprehension uses static key: `(1, "a")`
  --> src/mdtest_snippet.py:23:2
   |
23 | {(1, "a"): value.upper() for value in data}  # Constant tuple
   |  ^^^^^^^^


error[B035]: Dictionary comprehension uses static key: `constant`
  --> src/mdtest_snippet.py:25:2
   |
25 | {constant: value.upper() for value in data}
   |  ^^^^^^^^


error[B035]: Dictionary comprehension uses static key: `constant + constant`
  --> src/mdtest_snippet.py:27:2
   |
27 | {constant + constant: value.upper() for value in data}
   |  ^^^^^^^^^^^^^^^^^^^


error[B035]: Dictionary comprehension uses static key: `constant.attribute`
  --> src/mdtest_snippet.py:29:2
   |
29 | {constant.attribute: value.upper() for value in data}
   |  ^^^^^^^^^^^^^^^^^^


error[B035]: Dictionary comprehension uses static key: `constant[0]`
  --> src/mdtest_snippet.py:31:2
   |
31 | {constant[0]: value.upper() for value in data}
   |  ^^^^^^^^^^^


error[B035]: Dictionary comprehension uses static key: `tokens`
  --> src/mdtest_snippet.py:33:2
   |
33 | {tokens: token for token in tokens}
   |  ^^^^^^
```

<!-- fmt:on -->

## Python 3.15 dictionary unpacking

Unpacking each dictionary in a Python 3.15 dictionary comprehension does not use a static key.

<!-- fmt:off -->

```py
dicts = [{"key": "value"}]

# OK
{**dictionary for dictionary in dicts}

```

<!-- fmt:on -->
