# `redundant-backslash` (`E502`)

```toml
target-version = "py315"
lint.select = ["E502"]
lint.preview = true
```

## Dictionary entries

A backslash is redundant inside a dictionary display. An implicitly continued entry needs no delimiter.

<!-- fmt:off -->

```py
s = {
    # snapshot: redundant-backslash
    'x': 2 + \
    2
}


s = {
    'x': 2 +
    2
}

```

```snapshot
error[E502]: Redundant backslash
 --> src/mdtest_snippet.py:3:14
  |
3 |     'x': 2 + \
  |              ^
help: Remove redundant backslash
  |
2 |     # snapshot: redundant-backslash
  -     'x': 2 + \
3 +     'x': 2 + 
4 |     2
  |
```

<!-- fmt:on -->

## Set displays

A set display can also continue without a backslash.

<!-- fmt:off -->

```py
# snapshot: redundant-backslash
x = {2 + 4 \
  + 3}

```

```snapshot
error[E502]: Redundant backslash
 --> src/mdtest_snippet.py:2:12
  |
2 | x = {2 + 4 \
  |            ^
help: Remove redundant backslash
  |
1 | # snapshot: redundant-backslash
  - x = {2 + 4 \
2 + x = {2 + 4 
3 |   + 3}
  |
```

<!-- fmt:on -->

## Backslashes in comments

Backslashes inside comments are ignored; a continuation delimiter on a following expression line is still redundant.

<!-- fmt:off -->

```py
y = (
    2 + 2  # \
    + 3  # \
    # snapshot: redundant-backslash
    + 4 \
    + 3
)

```

```snapshot
error[E502]: Redundant backslash
 --> src/mdtest_snippet.py:5:9
  |
5 |     + 4 \
  |         ^
help: Remove redundant backslash
  |
4 |     # snapshot: redundant-backslash
  -     + 4 \
5 +     + 4 
6 |     + 3
  |
```

<!-- fmt:on -->

## Implicit string concatenation

A backslash is needed to join string literals across lines outside parentheses, but is redundant inside them.

<!-- fmt:off -->

```py
x = "abc" \
    "xyz"

# snapshot: redundant-backslash
x = ("abc" \
    "xyz")

```

```snapshot
error[E502]: Redundant backslash
 --> src/mdtest_snippet.py:5:12
  |
5 | x = ("abc" \
  |            ^
help: Remove redundant backslash
  |
4 | # snapshot: redundant-backslash
  - x = ("abc" \
5 + x = ("abc" 
6 |     "xyz")
  |
```

<!-- fmt:on -->
