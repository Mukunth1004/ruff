# `unraw-re-pattern` (`RUF039`)

```toml
target-version = "py315"
lint.preview = true
lint.select = ["RUF039"]
```

## `prefixmatch`

`re.prefixmatch`, added in Python 3.15, and `regex.prefixmatch` take a regular expression pattern as
their first argument.

```py
import re
import regex

re.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
regex.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
```

```snapshot
error[RUF039]: First argument to `re.prefixmatch()` is not raw string
 --> src/mdtest_snippet.py:4:16
  |
4 | re.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
  |                ^^^^
help: Replace with raw string
  |
3 |
  - re.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
4 + re.prefixmatch(r"\t", "abc")  # snapshot: unraw-re-pattern
5 | regex.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
  |
note: This is an unsafe fix and may change runtime behavior


error[RUF039]: First argument to `regex.prefixmatch()` is not raw string
 --> src/mdtest_snippet.py:5:19
  |
5 | regex.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
  |                   ^^^^
help: Replace with raw string
  |
4 | re.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
  - regex.prefixmatch("\t", "abc")  # snapshot: unraw-re-pattern
5 + regex.prefixmatch(r"\t", "abc")  # snapshot: unraw-re-pattern
  |
note: This is an unsafe fix and may change runtime behavior
```

## Pattern literals and escapes

<!-- fmt:off -->

The standard-library `re` functions report non-raw pattern literals, including when flags are
supplied.

```py
import re
import regex

# snapshot: unraw-re-pattern
re.compile('single free-spacing', flags=re.X)
```

```snapshot
error[RUF039]: First argument to `re.compile()` is not raw string
 --> src/mdtest_snippet.py:5:12
  |
5 | re.compile('single free-spacing', flags=re.X)
  |            ^^^^^^^^^^^^^^^^^^^^^
help: Replace with raw string
  |
4 | # snapshot: unraw-re-pattern
  - re.compile('single free-spacing', flags=re.X)
5 + re.compile(r'single free-spacing', flags=re.X)
6 | # snapshot: unraw-re-pattern
  |
```

Only the first argument is checked; a raw literal supplied as the second argument is unchanged.

```py
# snapshot: unraw-re-pattern
re.search('two', 'args')
# snapshot: unraw-re-pattern
re.split("raw", r'second')
```

```snapshot
error[RUF039]: First argument to `re.search()` is not raw string
 --> src/mdtest_snippet.py:7:11
  |
7 | re.search('two', 'args')
  |           ^^^^^
help: Replace with raw string
  |
6 | # snapshot: unraw-re-pattern
  - re.search('two', 'args')
7 + re.search(r'two', 'args')
8 | # snapshot: unraw-re-pattern
  |


error[RUF039]: First argument to `re.split()` is not raw string
 --> src/mdtest_snippet.py:9:10
  |
9 | re.split("raw", r'second')
  |          ^^^^^
help: Replace with raw string
   |
8  | # snapshot: unraw-re-pattern
   - re.split("raw", r'second')
9  + re.split(r"raw", r'second')
10 | # snapshot: unraw-re-pattern
   |
```

A Unicode-prefixed string cannot take a raw prefix, so Ruff reports it without a fix.

```py
# snapshot: unraw-re-pattern
re.sub(u'''nicode''', u"f(?i)rst")
```

```snapshot
error[RUF039]: First argument to `re.sub()` is not raw string
  --> src/mdtest_snippet.py:11:8
   |
11 | re.sub(u'''nicode''', u"f(?i)rst")
   |        ^^^^^^^^^^^^^
help: Replace with raw string
```

The same check recognizes the third-party `regex` module.

```py
# snapshot: unraw-re-pattern
regex.compile('single free-spacing', flags=regex.X)
```

```snapshot
error[RUF039]: First argument to `regex.compile()` is not raw string
  --> src/mdtest_snippet.py:13:15
   |
13 | regex.compile('single free-spacing', flags=regex.X)
   |               ^^^^^^^^^^^^^^^^^^^^^
help: Replace with raw string
   |
12 | # snapshot: unraw-re-pattern
   - regex.compile('single free-spacing', flags=regex.X)
13 + regex.compile(r'single free-spacing', flags=regex.X)
14 | # snapshot: unraw-re-pattern
   |
```

Its search and split functions check the first pattern argument as well.

```py
# snapshot: unraw-re-pattern
regex.search('two', 'args')
# snapshot: unraw-re-pattern
regex.split("raw", r'second')
```

```snapshot
error[RUF039]: First argument to `regex.search()` is not raw string
  --> src/mdtest_snippet.py:15:14
   |
15 | regex.search('two', 'args')
   |              ^^^^^
help: Replace with raw string
   |
14 | # snapshot: unraw-re-pattern
   - regex.search('two', 'args')
15 + regex.search(r'two', 'args')
16 | # snapshot: unraw-re-pattern
   |


error[RUF039]: First argument to `regex.split()` is not raw string
  --> src/mdtest_snippet.py:17:13
   |
17 | regex.split("raw", r'second')
   |             ^^^^^
help: Replace with raw string
   |
16 | # snapshot: unraw-re-pattern
   - regex.split("raw", r'second')
17 + regex.split(r"raw", r'second')
18 | # snapshot: unraw-re-pattern
   |
```

A Unicode-prefixed pattern has no fix here either.

```py
# snapshot: unraw-re-pattern
regex.sub(u'''nicode''', u"f(?i)rst")
```

```snapshot
error[RUF039]: First argument to `regex.sub()` is not raw string
  --> src/mdtest_snippet.py:19:11
   |
19 | regex.sub(u'''nicode''', u"f(?i)rst")
   |           ^^^^^^^^^^^^^
help: Replace with raw string
```

A multiline, triple-quoted pattern can receive a raw prefix.

```py
# snapshot: unraw-re-pattern
regex.template("""(?m)
    (?:ulti)?
    (?=(?<!(?<=(?!l)))
    l(?i:ne)
""", flags = regex.X)
```

```snapshot
error[RUF039]: First argument to `regex.template()` is not raw string
  --> src/mdtest_snippet.py:21:16
   |
21 |   regex.template("""(?m)
   |  ________________^
22 | |     (?:ulti)?
23 | |     (?=(?<!(?<=(?!l)))
24 | |     l(?i:ne)
25 | | """, flags = regex.X)
   | |___^
help: Replace with raw string
   |
20 | # snapshot: unraw-re-pattern
   - regex.template("""(?m)
21 + regex.template(r"""(?m)
22 |     (?:ulti)?
   |
```

Raw patterns, non-literals, missing arguments, and formatted-string expressions are accepted.

```py
re.compile(R'uppercase')
re.findall(not_literal)
re.finditer(0, literal_but_not_string)
re.fullmatch()  # no first argument
re.match('string' f'''concatenation''')
re.search(R"raw" r'concatenation')
re.split(rf"multiple", f"""lags""")
re.sub(FR'ee', '''as in free speech''')
re.subn(br"""eak your machine with rm -""", rf"""/""")
```

The corresponding `regex` forms and non-literal patterns are also accepted.

```py
regex.compile(R'uppercase')
regex.findall(not_literal)
regex.finditer(0, literal_but_not_string)
regex.fullmatch()  # no first argument
regex.match('string' f'''concatenation''')
regex.search(R"raw" r'concatenation')
regex.split(rf"multiple", f"""lags""")
regex.sub(FR'ee', '''as in free speech''')
regex.subn(br"""eak your machine with rm -""", rf"""/""")

regex.splititer(both, non_literal)
regex.subf(f, lambda _: r'means', '"format"')
regex.subfn(fn, f'''a$1n't''', lambda: "'function'")
```

A backspace escape is reported without a fix.

```py
# snapshot: unraw-re-pattern
re.compile("\b")  # without fix
```

```snapshot
error[RUF039]: First argument to `re.compile()` is not raw string
  --> src/mdtest_snippet.py:49:12
   |
49 | re.compile("\b")  # without fix
   |            ^^^^
help: Replace with raw string
```

Escaped single quotes are likewise reported without a fix in either quoting style.

```py
# snapshot: unraw-re-pattern
re.compile("\'")  # without fix
# snapshot: unraw-re-pattern
re.compile('\'')  # without fix
```

```snapshot
error[RUF039]: First argument to `re.compile()` is not raw string
  --> src/mdtest_snippet.py:51:12
   |
51 | re.compile("\'")  # without fix
   |            ^^^^
help: Replace with raw string


error[RUF039]: First argument to `re.compile()` is not raw string
  --> src/mdtest_snippet.py:53:12
   |
53 | re.compile('\'')  # without fix
   |            ^^^^
help: Replace with raw string
```

An explicit line continuation in the literal is reported without a fix.

```py
# snapshot: unraw-re-pattern
re.compile("a\
b")  # without fix

```

```snapshot
error[RUF039]: First argument to `re.compile()` is not raw string
  --> src/mdtest_snippet.py:55:12
   |
55 |   re.compile("a\
   |  ____________^
56 | | b")  # without fix
   | |__^
help: Replace with raw string
```

<!-- fmt:on -->

## Adjacent pattern parts

<!-- fmt:off -->

Within an implicitly concatenated bytes pattern, Ruff reports the non-raw first part and preserves
the adjacent raw part.

```py
import re
re.match(
    # snapshot: unraw-re-pattern
    b'reak'
    br'eak'
)
```

```snapshot
error[RUF039]: First argument to `re.match()` is not raw bytes literal
 --> src/mdtest_snippet.py:4:5
  |
4 |     b'reak'
  |     ^^^^^^^
help: Replace with raw bytes literal
  |
3 |     # snapshot: unraw-re-pattern
  -     b'reak'
4 +     rb'reak'
5 |     br'eak'
  |
```

Each non-raw part of a same-line concatenation receives its own diagnostic and fix.

```py
# snapshot: unraw-re-pattern
# snapshot: unraw-re-pattern
# snapshot: unraw-re-pattern
re.split(''U"""w"""U'')
```

```snapshot
error[RUF039]: First argument to `re.split()` is not raw string
  --> src/mdtest_snippet.py:10:10
   |
10 | re.split(''U"""w"""U'')
   |          ^^
help: Replace with raw string
   |
9  | # snapshot: unraw-re-pattern
   - re.split(''U"""w"""U'')
10 + re.split(r''U"""w"""U'')
11 | # snapshot: unraw-re-pattern
   |


error[RUF039]: First argument to `re.split()` is not raw string
  --> src/mdtest_snippet.py:10:12
   |
10 | re.split(''U"""w"""U'')
   |            ^^^^^^^^
help: Replace with raw string


error[RUF039]: First argument to `re.split()` is not raw string
  --> src/mdtest_snippet.py:10:20
   |
10 | re.split(''U"""w"""U'')
   |                    ^^^
help: Replace with raw string
```

Already raw parts are accepted while surrounding non-raw parts are reported.

```py
# snapshot: unraw-re-pattern
# snapshot: unraw-re-pattern
re.subn("()"r' am I'"??")
```

```snapshot
error[RUF039]: First argument to `re.subn()` is not raw string
  --> src/mdtest_snippet.py:13:9
   |
13 | re.subn("()"r' am I'"??")
   |         ^^^^
help: Replace with raw string
   |
12 | # snapshot: unraw-re-pattern
   - re.subn("()"r' am I'"??")
13 + re.subn(r"()"r' am I'"??")
14 | import regex
   |


error[RUF039]: First argument to `re.subn()` is not raw string
  --> src/mdtest_snippet.py:13:21
   |
13 | re.subn("()"r' am I'"??")
   |                     ^^^^
help: Replace with raw string
   |
12 | # snapshot: unraw-re-pattern
   - re.subn("()"r' am I'"??")
13 + re.subn("()"r' am I'r"??")
14 | import regex
   |
```

The same bytes-part check applies to `regex`.

```py
import regex
regex.match(
    # snapshot: unraw-re-pattern
    b'reak'
    br'eak'
)
```

```snapshot
error[RUF039]: First argument to `regex.match()` is not raw bytes literal
  --> src/mdtest_snippet.py:17:5
   |
17 |     b'reak'
   |     ^^^^^^^
help: Replace with raw bytes literal
   |
16 |     # snapshot: unraw-re-pattern
   -     b'reak'
17 +     rb'reak'
18 |     br'eak'
   |
```

Each non-raw part is reported for its split function.

```py
# snapshot: unraw-re-pattern
# snapshot: unraw-re-pattern
# snapshot: unraw-re-pattern
regex.split(''U"""w"""U'')
```

```snapshot
error[RUF039]: First argument to `regex.split()` is not raw string
  --> src/mdtest_snippet.py:23:13
   |
23 | regex.split(''U"""w"""U'')
   |             ^^
help: Replace with raw string
   |
22 | # snapshot: unraw-re-pattern
   - regex.split(''U"""w"""U'')
23 + regex.split(r''U"""w"""U'')
24 | # snapshot: unraw-re-pattern
   |


error[RUF039]: First argument to `regex.split()` is not raw string
  --> src/mdtest_snippet.py:23:15
   |
23 | regex.split(''U"""w"""U'')
   |               ^^^^^^^^
help: Replace with raw string


error[RUF039]: First argument to `regex.split()` is not raw string
  --> src/mdtest_snippet.py:23:23
   |
23 | regex.split(''U"""w"""U'')
   |                       ^^^
help: Replace with raw string
```

Raw and non-raw parts can also be mixed in its substitution patterns.

```py
# snapshot: unraw-re-pattern
# snapshot: unraw-re-pattern
regex.subn("()"r' am I'"??")

```

```snapshot
error[RUF039]: First argument to `regex.subn()` is not raw string
  --> src/mdtest_snippet.py:26:12
   |
26 | regex.subn("()"r' am I'"??")
   |            ^^^^
help: Replace with raw string
   |
25 | # snapshot: unraw-re-pattern
   - regex.subn("()"r' am I'"??")
26 + regex.subn(r"()"r' am I'"??")
   |


error[RUF039]: First argument to `regex.subn()` is not raw string
  --> src/mdtest_snippet.py:26:24
   |
26 | regex.subn("()"r' am I'"??")
   |                        ^^^^
help: Replace with raw string
   |
25 | # snapshot: unraw-re-pattern
   - regex.subn("()"r' am I'"??")
26 + regex.subn("()"r' am I'r"??")
   |
```

<!-- fmt:on -->
