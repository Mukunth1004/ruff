# `multiple-with-statements` (`SIM117`)

```toml
target-version = "py315"
lint.select = ["SIM117"]
```

## Nested context managers

Nested `with` statements can be combined into one statement. A comment between the headers
prevents the fix; a comment inside the body is preserved by the safe fix.

<!-- fmt:off -->

```py
# snapshot: multiple-with-statements
with A() as a:
    with B() as b:
        print("hello")

# snapshot: multiple-with-statements
with A():
    with B():
        with C():
            print("hello")

# snapshot: multiple-with-statements
with A() as a:
    # Unfixable due to placement of this comment.
    with B() as b:
        print("hello")

# snapshot: multiple-with-statements
with A() as a:
    with B() as b:
        # Fixable due to placement of this comment.
        print("hello")

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
 --> src/mdtest_snippet.py:2:1
  |
2 | / with A() as a:
3 | |     with B() as b:
  | |__________________^
help: Combine `with` statements
  |
1 | # snapshot: multiple-with-statements
  - with A() as a:
  -     with B() as b:
  -         print("hello")
2 + with A() as a, B() as b:
3 +     print("hello")
4 |
  |


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
 --> src/mdtest_snippet.py:7:1
  |
7 | / with A():
8 | |     with B():
  | |_____________^
help: Combine `with` statements
   |
6  | # snapshot: multiple-with-statements
   - with A():
   -     with B():
   -         with C():
   -             print("hello")
7  + with A(), B():
8  +     with C():
9  +         print("hello")
10 |
   |


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:13:1
   |
13 | / with A() as a:
14 | |     # Unfixable due to placement of this comment.
15 | |     with B() as b:
   | |__________________^
help: Combine `with` statements


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:19:1
   |
19 | / with A() as a:
20 | |     with B() as b:
   | |__________________^
help: Combine `with` statements
   |
18 | # snapshot: multiple-with-statements
   - with A() as a:
   -     with B() as b:
   -         # Fixable due to placement of this comment.
   -         print("hello")
19 + with A() as a, B() as b:
20 +     # Fixable due to placement of this comment.
21 +     print("hello")
22 |
   |
```

<!-- fmt:on -->

Additional statements in the outer body prevent combining the two context managers.

<!-- fmt:off -->

```py
# OK
with A() as a:
    a()
    with B() as b:
        print("hello")

# OK
with A() as a:
    with B() as b:
        print("hello")
    a()

```

<!-- fmt:on -->

Sync and async context managers cannot be combined with each other. Two nested `async with`
statements can be combined safely.

<!-- fmt:off -->

```py
# OK, can't merge async with and with.
async with A() as a:
    with B() as b:
        print("hello")

# OK, can't merge async with and with.
with A() as a:
    async with B() as b:
        print("hello")

# snapshot: multiple-with-statements
async with A() as a:
    async with B() as b:
        print("hello")

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:47:1
   |
47 | / async with A() as a:
48 | |     async with B() as b:
   | |________________________^
help: Combine `with` statements
   |
46 | # snapshot: multiple-with-statements
   - async with A() as a:
   -     async with B() as b:
   -         print("hello")
47 + async with A() as a, B() as b:
48 +     print("hello")
   |
```

<!-- fmt:on -->

## Parenthesized context managers and length

Either or both original context-manager lists may already be parenthesized.

<!-- fmt:off -->

```py
# snapshot: multiple-with-statements
with (
    A() as a,
    B() as b,
):
    with C() as c:
        print("hello")

# snapshot: multiple-with-statements
with A() as a:
    with (
        B() as b,
        C() as c,
    ):
        print("hello")

# snapshot: multiple-with-statements
with (
    A() as a,
    B() as b,
):
    with (
        C() as c,
        D() as d,
    ):
        print("hello")

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
 --> src/mdtest_snippet.py:2:1
  |
2 | / with (
3 | |     A() as a,
4 | |     B() as b,
5 | | ):
6 | |     with C() as c:
  | |__________________^
help: Combine `with` statements
  |
3 |     A() as a,
  -     B() as b,
4 +     B() as b,C() as c
5 | ):
  -     with C() as c:
  -         print("hello")
6 +     print("hello")
7 |
  |


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:10:1
   |
10 | / with A() as a:
11 | |     with (
12 | |         B() as b,
13 | |         C() as c,
14 | |     ):
   | |______^
help: Combine `with` statements
   |
9  | # snapshot: multiple-with-statements
   - with A() as a:
   -     with (
   -         B() as b,
   -         C() as c,
   -     ):
   -         print("hello")
10 + with (
11 +     A() as a, B() as b,
12 +     C() as c,
13 + ):
14 +     print("hello")
15 |
   |


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:18:1
   |
18 | / with (
19 | |     A() as a,
20 | |     B() as b,
21 | | ):
22 | |     with (
23 | |         C() as c,
24 | |         D() as d,
25 | |     ):
   | |______^
help: Combine `with` statements
   |
19 |     A() as a,
   -     B() as b,
20 +     B() as b,C() as c,
21 +     D() as d,
22 | ):
   -     with (
   -         C() as c,
   -         D() as d,
   -     ):
   -         print("hello")
23 +     print("hello")
24 |
   |
```

<!-- fmt:on -->

The replacement length handles non-ASCII characters; a result beyond the limit is reported without
a fix.

<!-- fmt:off -->

```py
# snapshot: multiple-with-statements
with A("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as a:
    with B("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as b:
        print("hello")

# snapshot: multiple-with-statements
with A("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ890") as a:
    with B("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as b:
        print("hello")

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:29:1
   |
29 | / with A("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as a:
30 | |     with B("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as b:
   | |__________________________________________________^
help: Combine `with` statements
   |
28 | # snapshot: multiple-with-statements
   - with A("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as a:
   -     with B("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as b:
   -         print("hello")
29 + with A("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as a, B("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as b:
30 +     print("hello")
31 |
   |


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:34:1
   |
34 | / with A("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ890") as a:
35 | |     with B("01ß9💣2ℝ8901ß9💣2ℝ8901ß9💣2ℝ89") as b:
   | |__________________________________________________^
help: Combine `with` statements
```

<!-- fmt:on -->

## Async function and mixed parent kinds

An async function can combine nested async context managers
([#3025](https://github.com/astral-sh/ruff/issues/3025)).

<!-- fmt:off -->

```py
async def main():
    async with A() as a: # snapshot: multiple-with-statements
        async with B() as b:
            print("async-inside!")

    return 0

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
 --> src/mdtest_snippet.py:2:5
  |
2 | /     async with A() as a: # snapshot: multiple-with-statements
3 | |         async with B() as b:
  | |____________________________^
help: Combine `with` statements
```

<!-- fmt:on -->

Alternating sync and async context managers are not merged across the differing statement kinds.

<!-- fmt:off -->

```py
# OK. Can't merge across different kinds of with statements.
with a as a2:
    async with b as b2:
        with c as c2:
            async with d as d2:
                f(a2, b2, c2, d2)

# OK. Can't merge across different kinds of with statements.
async with b as b2:
    with c as c2:
        async with d as d2:
            f(b2, c2, d2)

```

<!-- fmt:on -->

The combined body preserves newer Python syntax, including type parameters and nested f-strings.

<!-- fmt:off -->

```py
# snapshot: multiple-with-statements
with A() as a:
    with B() as b:
        type ListOrSet[T] = list[T] | set[T]

        class ClassA[T: str]:
            def method1(self) -> T:
                ...

        f" something { my_dict["key"] } something else "

        f"foo {f"bar {x}"} baz"

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:22:1
   |
22 | / with A() as a:
23 | |     with B() as b:
   | |__________________^
help: Combine `with` statements
   |
21 | # snapshot: multiple-with-statements
   - with A() as a:
   -     with B() as b:
   -         type ListOrSet[T] = list[T] | set[T]
22 + with A() as a, B() as b:
23 +     type ListOrSet[T] = list[T] | set[T]
24 |
   -         class ClassA[T: str]:
   -             def method1(self) -> T:
   -                 ...
25 +     class ClassA[T: str]:
26 +         def method1(self) -> T:
27 +             ...
28 |
   -         f" something { my_dict["key"] } something else "
29 +     f" something { my_dict["key"] } something else "
30 |
   -         f"foo {f"bar {x}"} baz"
31 +     f"foo {f"bar {x}"} baz"
   |
```

<!-- fmt:on -->

## Timeout scopes and nested parents

Timeout and cancellation scopes may remain as separate nested context managers.

<!-- fmt:off -->

```py
# Allow cascading for some statements.
import anyio
import asyncio
import trio

async with asyncio.timeout(1):
    async with A() as a:
        pass

async with A():
    async with asyncio.timeout(1):
        pass

async with asyncio.timeout(1):
    async with asyncio.timeout_at(1):
        async with anyio.CancelScope():
            async with anyio.fail_after(1):
                async with anyio.move_on_after(1):
                    async with trio.fail_after(1):
                        async with trio.fail_at(1):
                            async with trio.move_on_after(1):
                                async with trio.move_on_at(1):
                                    pass

```

<!-- fmt:on -->

A timeout manager already combined with another manager does not suppress the diagnostic.

<!-- fmt:off -->

```py
# snapshot: multiple-with-statements
async with asyncio.timeout(1), A():
    async with B():
        pass

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:26:1
   |
26 | / async with asyncio.timeout(1), A():
27 | |     async with B():
   | |___________________^
help: Combine `with` statements
   |
25 | # snapshot: multiple-with-statements
   - async with asyncio.timeout(1), A():
   -     async with B():
   -         pass
26 + async with asyncio.timeout(1), A(), B():
27 +     pass
28 |
   |
```

<!-- fmt:on -->

A matching nested pair is still combined under a parent of the other kind, or under an exempt
timeout parent ([#27800](https://github.com/astral-sh/ruff/issues/27800)).

<!-- fmt:off -->

```py
with A() as a:
    # snapshot: multiple-with-statements
    async with B() as b:
        async with C() as c:
            print(a, b, c)

async with A() as a:
    # snapshot: multiple-with-statements
    with B() as b:
        with C() as c:
            print(a, b, c)

async with asyncio.timeout(1):
    # snapshot: multiple-with-statements
    async with A() as a:
        async with B() as b:
            print(a, b)

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:32:5
   |
32 | /     async with B() as b:
33 | |         async with C() as c:
   | |____________________________^
help: Combine `with` statements
   |
31 |     # snapshot: multiple-with-statements
   -     async with B() as b:
   -         async with C() as c:
   -             print(a, b, c)
32 +     async with B() as b, C() as c:
33 +         print(a, b, c)
34 |
   |


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:38:5
   |
38 | /     with B() as b:
39 | |         with C() as c:
   | |______________________^
help: Combine `with` statements
   |
37 |     # snapshot: multiple-with-statements
   -     with B() as b:
   -         with C() as c:
   -             print(a, b, c)
38 +     with B() as b, C() as c:
39 +         print(a, b, c)
40 |
   |


error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
  --> src/mdtest_snippet.py:44:5
   |
44 | /     async with A() as a:
45 | |         async with B() as b:
   | |____________________________^
help: Combine `with` statements
   |
43 |     # snapshot: multiple-with-statements
   -     async with A() as a:
   -         async with B() as b:
   -             print(a, b)
44 +     async with A() as a, B() as b:
45 +         print(a, b)
   |
```

<!-- fmt:on -->

## Significant indentation and explicit continuations

Combining nested context managers preserves multiline string contents and explicitly continued
expressions even when their physical indentation differs from the surrounding block.

<!-- fmt:off -->

```py
while True:
    # snapshot: multiple-with-statements
    with A() as a:
        with B() as b:
            """this
is valid"""

            """the indentation on
            this line is significant"""

            "this is" \
"allowed too"

            ("so is"
"this for some reason")

```

```snapshot
error[SIM117]: Use a single `with` statement with multiple contexts instead of nested `with` statements
 --> src/mdtest_snippet.py:3:5
  |
3 | /     with A() as a:
4 | |         with B() as b:
  | |______________________^
help: Combine `with` statements
   |
2  |     # snapshot: multiple-with-statements
   -     with A() as a:
   -         with B() as b:
   -             """this
3  +     with A() as a, B() as b:
4  +         """this
5  | is valid"""
6  |
   -             """the indentation on
7  +         """the indentation on
8  |             this line is significant"""
9  |
   -             "this is" \
10 +         "this is" \
11 | "allowed too"
12 |
   -             ("so is"
13 +         ("so is"
14 | "this for some reason")
   |
```

<!-- fmt:on -->
