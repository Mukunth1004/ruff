# `unnecessary-dict-comprehension-for-iterable` (`C420`)

```toml
target-version = "py315"
lint.select = ["C420"]
```

## Constant dictionary values

Dictionary comprehensions with a constant value can use `dict.fromkeys`; a value-producing call is
accepted.

```py
def func():
    numbers = [1, 2, 3]
    {n: None for n in numbers}  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    for key, value in {n: 1 for n in [1, 2, 3]}.items():  # snapshot: unnecessary-dict-comprehension-for-iterable
        pass


def func():
    {n: 1.1 for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    {n: complex(3, 5) for n in [1, 2, 3]}  # ok
```

```snapshot
error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
 --> src/mdtest_snippet.py:3:5
  |
3 |     {n: None for n in numbers}  # snapshot: unnecessary-dict-comprehension-for-iterable
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable, value)`)
  |
2 |     numbers = [1, 2, 3]
  -     {n: None for n in numbers}  # snapshot: unnecessary-dict-comprehension-for-iterable
3 +     dict.fromkeys(numbers)  # snapshot: unnecessary-dict-comprehension-for-iterable
4 |
  |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
 --> src/mdtest_snippet.py:7:23
  |
7 |     for key, value in {n: 1 for n in [1, 2, 3]}.items():  # snapshot: unnecessary-dict-comprehension-for-iterable
  |                       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
  |
6 | def func():
  -     for key, value in {n: 1 for n in [1, 2, 3]}.items():  # snapshot: unnecessary-dict-comprehension-for-iterable
7 +     for key, value in dict.fromkeys([1, 2, 3], 1).items():  # snapshot: unnecessary-dict-comprehension-for-iterable
8 |         pass
  |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:12:5
   |
12 |     {n: 1.1 for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
11 | def func():
   -     {n: 1.1 for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable
12 +     dict.fromkeys([1, 2, 3], 1.1)  # snapshot: unnecessary-dict-comprehension-for-iterable
13 |
   |
```

Other immutable constant values are rewritten too, including when the comprehension is passed as an
argument.

```py
def func():
    def f(data):
        return data

    f({c: "a" for c in "12345"})  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    {n: True for n in [1, 2, 2]}  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    {n: b"hello" for n in (1, 2, 2)}  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    {n: ... for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    {n: False for n in {1: "a", 2: "b"}}  # snapshot: unnecessary-dict-comprehension-for-iterable
```

```snapshot
error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:21:7
   |
21 |     f({c: "a" for c in "12345"})  # snapshot: unnecessary-dict-comprehension-for-iterable
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
20 |
   -     f({c: "a" for c in "12345"})  # snapshot: unnecessary-dict-comprehension-for-iterable
21 +     f(dict.fromkeys("12345", "a"))  # snapshot: unnecessary-dict-comprehension-for-iterable
22 |
   |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:25:5
   |
25 |     {n: True for n in [1, 2, 2]}  # snapshot: unnecessary-dict-comprehension-for-iterable
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
24 | def func():
   -     {n: True for n in [1, 2, 2]}  # snapshot: unnecessary-dict-comprehension-for-iterable
25 +     dict.fromkeys([1, 2, 2], True)  # snapshot: unnecessary-dict-comprehension-for-iterable
26 |
   |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:29:5
   |
29 |     {n: b"hello" for n in (1, 2, 2)}  # snapshot: unnecessary-dict-comprehension-for-iterable
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
28 | def func():
   -     {n: b"hello" for n in (1, 2, 2)}  # snapshot: unnecessary-dict-comprehension-for-iterable
29 +     dict.fromkeys((1, 2, 2), b"hello")  # snapshot: unnecessary-dict-comprehension-for-iterable
30 |
   |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:33:5
   |
33 |     {n: ... for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
32 | def func():
   -     {n: ... for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable
33 +     dict.fromkeys([1, 2, 3], ...)  # snapshot: unnecessary-dict-comprehension-for-iterable
34 |
   |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:37:5
   |
37 |     {n: False for n in {1: "a", 2: "b"}}  # snapshot: unnecessary-dict-comprehension-for-iterable
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
36 | def func():
   -     {n: False for n in {1: "a", 2: "b"}}  # snapshot: unnecessary-dict-comprehension-for-iterable
37 +     dict.fromkeys({1: "a", 2: "b"}, False)  # snapshot: unnecessary-dict-comprehension-for-iterable
38 | def func():
   |
```

Tuple keys and values bound outside the comprehension can also be rewritten.

```py
def func():
    {(a, b): 1 for (a, b) in [(1, 2), (3, 4)]}  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    def f():
        return 1

    a = f()
    {n: a for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable


def func():
    values = ["a", "b", "c"]
    [{n: values for n in [1, 2, 3]}]  # snapshot: unnecessary-dict-comprehension-for-iterable
```

```snapshot
error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:39:5
   |
39 |     {(a, b): 1 for (a, b) in [(1, 2), (3, 4)]}  # snapshot: unnecessary-dict-comprehension-for-iterable
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
38 | def func():
   -     {(a, b): 1 for (a, b) in [(1, 2), (3, 4)]}  # snapshot: unnecessary-dict-comprehension-for-iterable
39 +     dict.fromkeys([(1, 2), (3, 4)], 1)  # snapshot: unnecessary-dict-comprehension-for-iterable
40 |
   |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:47:5
   |
47 |     {n: a for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable
   |     ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
46 |     a = f()
   -     {n: a for n in [1, 2, 3]}  # snapshot: unnecessary-dict-comprehension-for-iterable
47 +     dict.fromkeys([1, 2, 3], a)  # snapshot: unnecessary-dict-comprehension-for-iterable
48 |
   |


error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
  --> src/mdtest_snippet.py:52:6
   |
52 |     [{n: values for n in [1, 2, 3]}]  # snapshot: unnecessary-dict-comprehension-for-iterable
   |      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
   |
51 |     values = ["a", "b", "c"]
   -     [{n: values for n in [1, 2, 3]}]  # snapshot: unnecessary-dict-comprehension-for-iterable
52 +     [dict.fromkeys([1, 2, 3], values)]  # snapshot: unnecessary-dict-comprehension-for-iterable
53 | def func():
   |
```

Filters, multiple generators, value-producing calls, dependent values, and transformed keys are
accepted.

```py
def func():
    {n: 1 for n in [1, 2, 3, 4, 5] if n < 3}  # OK


def func():
    {n: 1 for c in [1, 2, 3, 4, 5] for n in [1, 2, 3] if c < 3}  # OK


def func():
    def f():
        pass

    {n: f() for n in [1, 2, 3]}  # OK


def func():
    {n: n for n in [1, 2, 3, 4, 5]}  # OK


def func():
    def f():
        return {n: 1 for c in [1, 2, 3, 4, 5] for n in [1, 2, 3]}  # OK

    f()


def func():
    {(a, b): a + b for (a, b) in [(1, 2), (3, 4)]}  # OK

```

## Builtin values

A builtin value such as `NotImplemented` is defined outside the comprehension and can be passed to
`dict.fromkeys`.

```py
# snapshot: unnecessary-dict-comprehension-for-iterable
{x: NotImplemented for x in "XY"}

```

```snapshot
error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
 --> src/mdtest_snippet.py:2:1
  |
2 | {x: NotImplemented for x in "XY"}
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable)`)
  |
1 | # snapshot: unnecessary-dict-comprehension-for-iterable
  - {x: NotImplemented for x in "XY"}
2 + dict.fromkeys("XY", NotImplemented)
  |
```

## Adjacent operators

The fix inserts a space when the replacement follows an operator without whitespace.

```py
# snapshot: unnecessary-dict-comprehension-for-iterable
foo or{x: None for x in bar}

```

```snapshot
error[C420]: Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
 --> src/mdtest_snippet.py:2:7
  |
2 | foo or{x: None for x in bar}
  |       ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `dict.fromkeys(iterable, value)`)
  |
1 | # snapshot: unnecessary-dict-comprehension-for-iterable
  - foo or{x: None for x in bar}
2 + foo or dict.fromkeys(bar)
  |
```

## Side-effecting assignment targets

Assignment targets that update an attribute or item are accepted because replacing the comprehension
would change those side effects.

```py
class C: a = None
{C.a: None for C.a in "abc"}
print(C.a)

x = [None]
{x[0]: None for x[0] in "abc"}
print(x)
```

A slice assignment target is accepted too.

```py
class C(list):
    def __getitem__(self, index, /):
        item = super().__getitem__(index)
        if isinstance(index, slice): item = tuple(item)
        return item
x = C()
{x[:0]: None for x[:0] in "abc"}
print(x)
```

The same restriction applies to an attribute inside a tuple target.

```py
class C:
    a = None

def func():
    {(C.a,): None for (C.a,) in "abc"}  # OK
```

Tuple targets containing attribute, item, or slice assignments are accepted.

```py
def func():
    obj = type('obj', (), {'attr': 1})()
    {(obj.attr,): None for (obj.attr,) in "abc"}  # OK


def func():
    lst = [1, 2, 3]
    {(lst[0],): None for (lst[0],) in "abc"}  # OK


def func():
    lst = [1, 2, 3, 4, 5]
    {(lst[1:3],): None for (lst[1:3],) in "abc"}  # OK

```
