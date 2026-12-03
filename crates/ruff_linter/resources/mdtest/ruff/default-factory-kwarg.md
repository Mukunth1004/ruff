# `default-factory-kwarg` (`RUF026`)

```toml
target-version = "py315"
lint.select = ["RUF026"]
```

## Positional default factories

<!-- fmt:off -->

`default_factory` is positional-only in `collections.defaultdict`. A literal `None` is not reported by this check.

```py
from collections import defaultdict



def func():
    defaultdict(default_factory=None)  # ok
```

Passing a recognized callable as `default_factory=` is reported. The unsafe fix moves it to the first positional argument.

```py


def func():
    # snapshot: default-factory-kwarg
    defaultdict(default_factory=int)  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:11:5
   |
11 |     defaultdict(default_factory=int)  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=int)`
   |
10 |     # snapshot: default-factory-kwarg
   -     defaultdict(default_factory=int)  # RUF026
11 +     defaultdict(int)  # RUF026
12 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Other built-in factories are checked in the same way.

```py


def func():
    # error: 5 [default-factory-kwarg] "`default_factory` is a positional-only argument to `defaultdict`"
    defaultdict(default_factory=float)  # RUF026


def func():
    # error: 5 [default-factory-kwarg] "`default_factory` is a positional-only argument to `defaultdict`"
    defaultdict(default_factory=dict)  # RUF026


def func():
    # error: 5 [default-factory-kwarg] "`default_factory` is a positional-only argument to `defaultdict`"
    defaultdict(default_factory=list)  # RUF026


def func():
    # error: 5 [default-factory-kwarg] "`default_factory` is a positional-only argument to `defaultdict`"
    defaultdict(default_factory=tuple)  # RUF026
```

Local functions, lambdas, imported constructors, and callable instances are recognized too.

```py


def func():
    def foo():
        pass

    # snapshot: default-factory-kwarg
    defaultdict(default_factory=foo)  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:39:5
   |
39 |     defaultdict(default_factory=foo)  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=foo)`
   |
38 |     # snapshot: default-factory-kwarg
   -     defaultdict(default_factory=foo)  # RUF026
39 +     defaultdict(foo)  # RUF026
40 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py


def func():
    # snapshot: default-factory-kwarg
    defaultdict(default_factory=lambda: 1)  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:44:5
   |
44 |     defaultdict(default_factory=lambda: 1)  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=lambda: 1)`
   |
43 |     # snapshot: default-factory-kwarg
   -     defaultdict(default_factory=lambda: 1)  # RUF026
44 +     defaultdict(lambda: 1)  # RUF026
45 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py


def func():
    from collections import deque

    # snapshot: default-factory-kwarg
    defaultdict(default_factory=deque)  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:51:5
   |
51 |     defaultdict(default_factory=deque)  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=deque)`
   |
50 |     # snapshot: default-factory-kwarg
   -     defaultdict(default_factory=deque)  # RUF026
51 +     defaultdict(deque)  # RUF026
52 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py


def func():
    class MyCallable:
        def __call__(self):
            pass

    # snapshot: default-factory-kwarg
    defaultdict(default_factory=MyCallable())  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:60:5
   |
60 |     defaultdict(default_factory=MyCallable())  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=MyCallable())`
   |
59 |     # snapshot: default-factory-kwarg
   -     defaultdict(default_factory=MyCallable())  # RUF026
60 +     defaultdict(MyCallable())  # RUF026
61 |
   |
note: This is an unsafe fix and may change runtime behavior
```

The replacement preserves other keyword arguments regardless of their position.

```py


def func():
    # snapshot: default-factory-kwarg
    defaultdict(default_factory=tuple, member=1)  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:65:5
   |
65 |     defaultdict(default_factory=tuple, member=1)  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=tuple)`
   |
64 |     # snapshot: default-factory-kwarg
   -     defaultdict(default_factory=tuple, member=1)  # RUF026
65 +     defaultdict(tuple, member=1)  # RUF026
66 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py


def func():
    # snapshot: default-factory-kwarg
    defaultdict(member=1, default_factory=tuple)  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:70:5
   |
70 |     defaultdict(member=1, default_factory=tuple)  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=tuple)`
   |
69 |     # snapshot: default-factory-kwarg
   -     defaultdict(member=1, default_factory=tuple)  # RUF026
70 +     defaultdict(tuple, member=1)  # RUF026
71 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A trailing comma is retained when the call is rewritten.

```py


def func():
    # snapshot: default-factory-kwarg
    defaultdict(member=1, default_factory=tuple,)  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:75:5
   |
75 |     defaultdict(member=1, default_factory=tuple,)  # RUF026
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `defaultdict(default_factory=tuple)`
   |
74 |     # snapshot: default-factory-kwarg
   -     defaultdict(member=1, default_factory=tuple,)  # RUF026
75 +     defaultdict(tuple, member=1,)  # RUF026
76 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Multiline calls preserve the remaining keyword arguments.

```py


def func():
    # snapshot: default-factory-kwarg
    defaultdict(
        member=1,
        default_factory=tuple,
    )  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:80:5
   |
80 | /     defaultdict(
81 | |         member=1,
82 | |         default_factory=tuple,
83 | |     )  # RUF026
   | |_____^
help: Replace with `defaultdict(default_factory=tuple)`
   |
80 |     defaultdict(
   -         member=1,
   -         default_factory=tuple,
81 +         tuple, member=1,
82 |     )  # RUF026
   |
note: This is an unsafe fix and may change runtime behavior
```

```py


def func():
    # snapshot: default-factory-kwarg
    defaultdict(
        default_factory=tuple,
        member=1,
    )  # RUF026
```

```snapshot
error[RUF026]: `default_factory` is a positional-only argument to `defaultdict`
  --> src/mdtest_snippet.py:88:5
   |
88 | /     defaultdict(
89 | |         default_factory=tuple,
90 | |         member=1,
91 | |     )  # RUF026
   | |_____^
help: Replace with `defaultdict(default_factory=tuple)`
   |
88 |     defaultdict(
   -         default_factory=tuple,
   -         member=1,
89 +         tuple, member=1,
90 |     )  # RUF026
   |
note: This is an unsafe fix and may change runtime behavior
```

Non-callable literal values are not reported.

```py




def func():
    defaultdict(default_factory=1)  # OK


def func():
    defaultdict(default_factory="wdefwef")  # OK


def func():
    defaultdict(default_factory=[1, 2, 3])  # OK
```

Omitting the factory or supplying it positionally is accepted.

```py


def func():
    defaultdict()  # OK


def func():
    defaultdict(int)  # OK


def func():
    defaultdict(list)  # OK


def func():
    defaultdict(dict)  # OK


def func():
    defaultdict(dict, default_factory=list)  # OK


def func():
    def constant_factory(value):
        return lambda: value

    defaultdict(constant_factory("<missing>"))
```

Template string literals are not callable factories.

```py

def func():
    defaultdict(default_factory=t"")  # OK


def func():
    defaultdict(default_factory=t"hello")  # OK

```

<!-- fmt:on -->
