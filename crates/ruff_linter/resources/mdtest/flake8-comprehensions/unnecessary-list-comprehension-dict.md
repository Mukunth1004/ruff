# `unnecessary-list-comprehension-dict` (`C404`)

```toml
target-version = "py315"
lint.select = ["C404"]
```

## List comprehensions passed to dict

A list comprehension yielding key-value pairs can be rewritten as a dictionary comprehension.
Additional keywords are accepted.

```py
# snapshot: unnecessary-list-comprehension-dict
dict([(i, i) for i in range(3)])
dict([(i, i) for i in range(3)], z=4)

```

```snapshot
error[C404]: Unnecessary list comprehension (rewrite as a dict comprehension)
 --> src/mdtest_snippet.py:2:1
  |
2 | dict([(i, i) for i in range(3)])
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a dict comprehension
  |
1 | # snapshot: unnecessary-list-comprehension-dict
  - dict([(i, i) for i in range(3)])
2 + {i: i for i in range(3)}
3 | dict([(i, i) for i in range(3)], z=4)
  |
note: This is an unsafe fix and may change runtime behavior
```
