# `unclear-boolean-precedence` (`RUF021`)

```toml
target-version = "py315"
lint.select = ["RUF021"]
```

## Boolean operator precedence

<!-- fmt:off -->

`and` binds more tightly than `or`. Ruff safely adds parentheses around an unparenthesized
conjunction in a mixed chain, including when the line has a long trailing comment. See Python’s
[operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence).

```py

a, b, c = 1, 0, 2
# snapshot: unclear-boolean-precedence
x = a or b and c  # RUF021: => `a or (b and c)`
# snapshot: unclear-boolean-precedence
x = a or b and c  # looooooooooooooooooooooooooooooong comment but it won't prevent an autofix
```

```snapshot
error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
 --> src/mdtest_snippet.py:4:10
  |
4 | x = a or b and c  # RUF021: => `a or (b and c)`
  |          ^^^^^^^
help: Parenthesize the `and` subexpression
  |
3 | # snapshot: unclear-boolean-precedence
  - x = a or b and c  # RUF021: => `a or (b and c)`
4 + x = a or (b and c)  # RUF021: => `a or (b and c)`
5 | # snapshot: unclear-boolean-precedence
  |


error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
 --> src/mdtest_snippet.py:6:10
  |
6 | x = a or b and c  # looooooooooooooooooooooooooooooong comment but it won't prevent an autofix
  |          ^^^^^^^
help: Parenthesize the `and` subexpression
  |
5 | # snapshot: unclear-boolean-precedence
  - x = a or b and c  # looooooooooooooooooooooooooooooong comment but it won't prevent an autofix
6 + x = a or (b and c)  # looooooooooooooooooooooooooooooong comment but it won't prevent an autofix
7 |
  |
```

A conjunction before `or` is parenthesized too.

```py

a, b, c = 0, 1, 2
# snapshot: unclear-boolean-precedence
y = a and b or c  # RUF021: => `(a and b) or c`
```

```snapshot
error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:10:5
   |
10 | y = a and b or c  # RUF021: => `(a and b) or c`
   |     ^^^^^^^
help: Parenthesize the `and` subexpression
   |
9  | # snapshot: unclear-boolean-precedence
   - y = a and b or c  # RUF021: => `(a and b) or c`
10 + y = (a and b) or c  # RUF021: => `(a and b) or c`
11 |
   |
```

The same fix makes precedence explicit in an `if` condition.

```py

a, b, c, d = 1, 2, 0, 3
# snapshot: unclear-boolean-precedence
if a or b or c and d:  # RUF021: => `a or b or (c and d)`
    pass
```

```snapshot
error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:14:14
   |
14 | if a or b or c and d:  # RUF021: => `a or b or (c and d)`
   |              ^^^^^^^
help: Parenthesize the `and` subexpression
   |
13 | # snapshot: unclear-boolean-precedence
   - if a or b or c and d:  # RUF021: => `a or b or (c and d)`
14 + if a or b or (c and d):  # RUF021: => `a or b or (c and d)`
15 |     pass
   |
```

Mixed operators are reported in an `elif` condition as well.

```py

a, b, c, d = 0, 0, 2, 3

if bool():
    pass
# snapshot: unclear-boolean-precedence
elif a or b and c or d:  # RUF021: => `a or (b and c) or d`
    pass
```

```snapshot
error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:22:11
   |
22 | elif a or b and c or d:  # RUF021: => `a or (b and c) or d`
   |           ^^^^^^^
help: Parenthesize the `and` subexpression
   |
21 | # snapshot: unclear-boolean-precedence
   - elif a or b and c or d:  # RUF021: => `a or (b and c) or d`
22 + elif a or (b and c) or d:  # RUF021: => `a or (b and c) or d`
23 |     pass
   |
```

Each conjunction in a `while` condition gets its own diagnostic and fix.

```py

a, b, c, d = 0, 1, 0, 2
# snapshot: unclear-boolean-precedence
# snapshot: unclear-boolean-precedence
while a and b or c and d:  # RUF021: => `(a and b) or (c and d)`
    pass
```

```snapshot
error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:28:7
   |
28 | while a and b or c and d:  # RUF021: => `(a and b) or (c and d)`
   |       ^^^^^^^
help: Parenthesize the `and` subexpression
   |
27 | # snapshot: unclear-boolean-precedence
   - while a and b or c and d:  # RUF021: => `(a and b) or (c and d)`
28 + while (a and b) or c and d:  # RUF021: => `(a and b) or (c and d)`
29 |     pass
   |


error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:28:18
   |
28 | while a and b or c and d:  # RUF021: => `(a and b) or (c and d)`
   |                  ^^^^^^^
help: Parenthesize the `and` subexpression
   |
27 | # snapshot: unclear-boolean-precedence
   - while a and b or c and d:  # RUF021: => `(a and b) or (c and d)`
28 + while a and b or (c and d):  # RUF021: => `(a and b) or (c and d)`
29 |     pass
   |
```

A filter in a comprehension is checked in the same way.

```py

b, c, d, e = 2, 3, 0, 4
# snapshot: unclear-boolean-precedence
z = [a for a in range(5) if a or b or c or d and e]
```

```snapshot
error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:33:44
   |
33 | z = [a for a in range(5) if a or b or c or d and e]
   |                                            ^^^^^^^
help: Parenthesize the `and` subexpression
   |
32 | # snapshot: unclear-boolean-precedence
   - z = [a for a in range(5) if a or b or c or d and e]
33 + z = [a for a in range(5) if a or b or c or (d and e)]
34 |
   |
```

`not` binds more tightly than both operators. Ruff only parenthesizes the conjunction, preserving
any existing parentheses around its operand.

```py

a, b, c, d = 0, 1, 3, 0
# snapshot: unclear-boolean-precedence
assert not a and b or c or d  # RUF021: => `(not a and b) or c or d`

# snapshot: unclear-boolean-precedence
if (not a) and b or c or d:  # RUF021: => `((not a) and b) or c or d`
    if (not a and b) or c or d:  # OK
        pass
```

```snapshot
error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:37:8
   |
37 | assert not a and b or c or d  # RUF021: => `(not a and b) or c or d`
   |        ^^^^^^^^^^^
help: Parenthesize the `and` subexpression
   |
36 | # snapshot: unclear-boolean-precedence
   - assert not a and b or c or d  # RUF021: => `(not a and b) or c or d`
37 + assert (not a and b) or c or d  # RUF021: => `(not a and b) or c or d`
38 |
   |


error[RUF021]: Parenthesize `a and b` expressions when chaining `and` and `or` together, to make the precedence clear
  --> src/mdtest_snippet.py:40:4
   |
40 | if (not a) and b or c or d:  # RUF021: => `((not a) and b) or c or d`
   |    ^^^^^^^^^^^^^
help: Parenthesize the `and` subexpression
   |
39 | # snapshot: unclear-boolean-precedence
   - if (not a) and b or c or d:  # RUF021: => `((not a) and b) or c or d`
40 + if ((not a) and b) or c or d:  # RUF021: => `((not a) and b) or c or d`
41 |     if (not a and b) or c or d:  # OK
   |
```

Chains using only `and` or only `or` are accepted.

```py


x = not a and c  # OK

if a or b or c:  # OK
    pass

while a and b and c:  # OK
    pass

```

An unparenthesized `not` does not trigger this rule on its own.

```py

x = not a or not b or not c  # OK
```

Already parenthesized combinations are accepted.

```py


a, b, c = 1, 0, 2
x = a or (b and c)  # OK
x2 = (a or b) and c  # OK
x3 = (a or b) or c  # OK
x4 = (a and b) and c  # OK
```

Either explicit grouping of `and` and `or` is accepted.

```py

a, b, c = 0, 1, 2
y = (a and b) or c  # OK
yy = a and (b or c)  # OK

```

Explicit grouping is also accepted in `if` and `elif` conditions.

```py
a, b, c, d = 1, 2, 0, 3
if a or b or (c and d):  # OK
    pass

a, b, c, d = 0, 0, 2, 3

if bool():
    pass
elif a or (b and c) or d:  # OK
    pass
```

The same holds for loops and comprehension filters.

```py

a, b, c, d = 0, 1, 0, 2
while (a and b) or (c and d):  # OK
    pass

b, c, d, e = 2, 3, 0, 4
z = [a for a in range(5) if a or b or c or (d and e)]  # OK
```

Parenthesized negations and conjunctions are accepted in nested conditions and assertions.

```py

a, b = 1, 2
if (not a) or b:  # OK
    if (not a) and b:  # OK
        pass

a, b, c, d = 0, 1, 3, 0
assert ((not a) and b) or c or d  # OK

```

<!-- fmt:on -->
