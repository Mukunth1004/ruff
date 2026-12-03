# `starmap-zip` (`RUF058`)

```toml
target-version = "py315"
lint.select = ["RUF058"]
```

## Replacing `starmap` over `zip`

`starmap(func, zip(...))` can use `map`. With no iterable supplied to `zip`, the safe fix passes an
empty list to `map`.

<!-- fmt:off -->

```py
from itertools import starmap

# snapshot: starmap-zip
starmap(func, zip())
```

```snapshot
error[RUF058]: `itertools.starmap` called on `zip` iterable
 --> src/mdtest_snippet.py:4:1
  |
4 | starmap(func, zip())
  | ^^^^^^^^^^^^^^^^^^^^
help: Use `map` instead
  |
3 | # snapshot: starmap-zip
  - starmap(func, zip())
4 + map(func, [])
5 | # snapshot: starmap-zip
  |
```

An existing iterable becomes the corresponding argument to `map`.

```py
# snapshot: starmap-zip
starmap(func, zip([]))
```

```snapshot
error[RUF058]: `itertools.starmap` called on `zip` iterable
 --> src/mdtest_snippet.py:6:1
  |
6 | starmap(func, zip([]))
  | ^^^^^^^^^^^^^^^^^^^^^^
help: Use `map` instead
  |
5 | # snapshot: starmap-zip
  - starmap(func, zip([]))
6 + map(func, [])
7 | # snapshot: starmap-zip
  |
```

Multiple iterables and a trailing comma are preserved.

```py
# snapshot: starmap-zip
starmap(func, zip(a, b, c,),)
```

```snapshot
error[RUF058]: `itertools.starmap` called on `zip` iterable
 --> src/mdtest_snippet.py:8:1
  |
8 | starmap(func, zip(a, b, c,),)
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `map` instead
  |
7 | # snapshot: starmap-zip
  - starmap(func, zip(a, b, c,),)
8 + map(func, a, b, c,)
9 | map = {}
  |
```

If `map` is shadowed, Ruff still reports `starmap` over `zip` but does not offer a fix
([#15786](https://github.com/astral-sh/ruff/issues/15786)).

```py
map = {}
# snapshot: starmap-zip
for _ in starmap(print, zip("A", "12")):
    pass

```

```snapshot
error[RUF058]: `itertools.starmap` called on `zip` iterable
  --> src/mdtest_snippet.py:11:10
   |
11 | for _ in starmap(print, zip("A", "12")):
   |          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Use `map` instead
```

<!-- fmt:on -->
