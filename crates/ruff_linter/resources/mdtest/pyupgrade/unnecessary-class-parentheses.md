# `unnecessary-class-parentheses` (`UP039`)

```toml
target-version = "py315"
lint.select = ["UP039"]
```

## Classes without bases

An empty base list is unnecessary. The safe fix removes the parentheses from the class header.

<!-- fmt:off -->

```py
# snapshot: unnecessary-class-parentheses
class A():
    pass


```

```snapshot
error[UP039]: Unnecessary parentheses after class definition
 --> src/mdtest_snippet.py:2:8
  |
2 | class A():
  |        ^^
help: Remove parentheses
  |
1 | # snapshot: unnecessary-class-parentheses
  - class A():
2 + class A:
3 |     pass
  |
```

An explicit line continuation after the empty parentheses is preserved by the safe fix.

```py
# snapshot: unnecessary-class-parentheses
class A() \
    :
    pass


```

```snapshot
error[UP039]: Unnecessary parentheses after class definition
 --> src/mdtest_snippet.py:7:8
  |
7 | class A() \
  |        ^^
help: Remove parentheses
  |
6 | # snapshot: unnecessary-class-parentheses
  - class A() \
7 + class A \
8 |     :
  |
```

Decorated classes are checked in the same way.

```py
@decorator()
# error: 8 [unnecessary-class-parentheses] "Unnecessary parentheses after class definition"
class A():
    pass
```

```py

@decorator
# error: 8 [unnecessary-class-parentheses] "Unnecessary parentheses after class definition"
class A():
    pass
```

Classes without parentheses, classes with a base, and classes with a metaclass are accepted.

```py

# OK
class A:
    pass


class A(A):
    pass


class A(metaclass=type):
    pass


@decorator()
class A:
    pass

@decorator
class A:
    pass


```

A multiline empty base list containing a comment is removed by an unsafe fix.

```py
# snapshot: unnecessary-class-parentheses
class Foo(
    # text
): ...

```

```snapshot
error[UP039]: Unnecessary parentheses after class definition
  --> src/mdtest_snippet.py:45:10
   |
45 |   class Foo(
   |  __________^
46 | |     # text
47 | | ): ...
   | |_^
help: Remove parentheses
   |
44 | # snapshot: unnecessary-class-parentheses
   - class Foo(
   -     # text
   - ): ...
45 + class Foo: ...
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
