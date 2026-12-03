# `unnecessary-generator-dict` (`C402`)

```toml
target-version = "py315"
lint.select = ["C402"]
```

## Generators passed to dict

A generator yielding key-value pairs can be rewritten as a dictionary comprehension. Additional
keyword arguments are accepted.

```py
# snapshot: unnecessary-generator-dict
dict((x, x) for x in range(3))
# snapshot: unnecessary-generator-dict
dict(
    (x, x) for x in range(3)
)
dict(((x, x) for x in range(3)), z=3)

```

```snapshot
error[C402]: Unnecessary generator (rewrite as a dict comprehension)
 --> src/mdtest_snippet.py:2:1
  |
2 | dict((x, x) for x in range(3))
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Rewrite as a dict comprehension
  |
1 | # snapshot: unnecessary-generator-dict
  - dict((x, x) for x in range(3))
2 + {x: x for x in range(3)}
3 | # snapshot: unnecessary-generator-dict
  |
note: This is an unsafe fix and may change runtime behavior


error[C402]: Unnecessary generator (rewrite as a dict comprehension)
 --> src/mdtest_snippet.py:4:1
  |
4 | / dict(
5 | |     (x, x) for x in range(3)
6 | | )
  | |_^
help: Rewrite as a dict comprehension
  |
3 | # snapshot: unnecessary-generator-dict
  - dict(
  -     (x, x) for x in range(3)
  - )
4 + {
5 +     x: x for x in range(3)
6 + }
7 | dict(((x, x) for x in range(3)), z=3)
  |
note: This is an unsafe fix and may change runtime behavior
```
