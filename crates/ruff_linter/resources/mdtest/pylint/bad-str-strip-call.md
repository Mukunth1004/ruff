# `bad-str-strip-call` (`PLE1310`)

```toml
target-version = "py315"
lint.select = ["PLE1310"]
lint.pylint.allow-dunder-method-names = ["__special_custom_magic__"]
```

## Literal character sets

<!-- fmt:off -->

Ruff reports duplicate characters in the literal passed to `strip`; `strip` treats its argument as
a set of characters rather than as a substring.

```py
# snapshot: bad-str-strip-call
"Hello World".strip("Hello")


```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
 --> src/mdtest_snippet.py:2:21
  |
2 | "Hello World".strip("Hello")
  |                     ^^^^^^^
```

Ruff recognizes Unicode- and raw-prefixed literals. Escape sequences are evaluated before checking
for repeated characters.

```py
# snapshot: bad-str-strip-call
"Hello World".strip(u"Hello")

# snapshot: bad-str-strip-call
"Hello World".strip(r"Hello")

# error: 21 [bad-str-strip-call] "String `strip` call contains duplicate characters"
"Hello World".strip("Hello\t")

# error: 21 [bad-str-strip-call] "String `strip` call contains duplicate characters"
"Hello World".strip(r"Hello\t")

# error: 21 [bad-str-strip-call] "String `strip` call contains duplicate characters"
"Hello World".strip("Hello\\")

# error: 21 [bad-str-strip-call] "String `strip` call contains duplicate characters"
"Hello World".strip(r"Hello\\")
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
 --> src/mdtest_snippet.py:6:21
  |
6 | "Hello World".strip(u"Hello")
  |                     ^^^^^^^^


error[PLE1310]: String `strip` call contains duplicate characters
 --> src/mdtest_snippet.py:9:21
  |
9 | "Hello World".strip(r"Hello")
  |                     ^^^^^^^^
```

Unicode characters are checked as well.

```py

# snapshot: bad-str-strip-call
"Hello World".strip("🤣🤣🤣🤣🙃👀😀")
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
  --> src/mdtest_snippet.py:24:21
   |
24 | "Hello World".strip("🤣🤣🤣🤣🙃👀😀")
   |                     ^^^^^^^^^^^^^^^^
```

The diagnostic can span a multiline literal.

```py

"Hello World".strip(
    # snapshot: bad-str-strip-call
    """
there are a lot of characters to strip
"""
)
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
  --> src/mdtest_snippet.py:28:5
   |
28 | /     """
29 | | there are a lot of characters to strip
30 | | """
   | |___^
```

Explicitly continued adjacent literals form one argument.

```py

# snapshot: bad-str-strip-call
"Hello World".strip("can we get a long " \
                    "string of characters to strip " \
                    "please?")
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
  --> src/mdtest_snippet.py:34:21
   |
34 |   "Hello World".strip("can we get a long " \
   |  _____________________^
35 | |                     "string of characters to strip " \
36 | |                     "please?")
   | |_____________________________^
```

The same applies to implicit string concatenation.

```py

"Hello World".strip(
    # snapshot: bad-str-strip-call
    "can we get a long "
    "string of characters to strip "
    "please?"
)
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
  --> src/mdtest_snippet.py:40:5
   |
40 | /     "can we get a long "
41 | |     "string of characters to strip "
42 | |     "please?"
   | |_____________^
```

Escaped characters within adjacent literals remain part of that argument.

```py

"Hello World".strip(
    # snapshot: bad-str-strip-call
    "can \t we get a long"
    "string \t of characters to strip"
    "please?"
)
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
  --> src/mdtest_snippet.py:47:5
   |
47 | /     "can \t we get a long"
48 | |     "string \t of characters to strip"
49 | |     "please?"
   | |_____________^
```

An argument with no repeated characters is accepted.

```py

"Hello World".strip(
    "abc def"
    "ghi"
)
```

The `lstrip` and `rstrip` messages suggest `removeprefix` and `removesuffix`, respectively. Byte
literals are also checked.

```py

# snapshot: bad-str-strip-call
u''.strip('http://')

# snapshot: bad-str-strip-call
u''.lstrip('http://')

# snapshot: bad-str-strip-call
b''.rstrip(b'http://')
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
  --> src/mdtest_snippet.py:58:11
   |
58 | u''.strip('http://')
   |           ^^^^^^^^^


error[PLE1310]: String `lstrip` call contains duplicate characters (did you mean `removeprefix`?)
  --> src/mdtest_snippet.py:61:12
   |
61 | u''.lstrip('http://')
   |            ^^^^^^^^^


error[PLE1310]: String `rstrip` call contains duplicate characters (did you mean `removesuffix`?)
  --> src/mdtest_snippet.py:64:12
   |
64 | b''.rstrip(b'http://')
   |            ^^^^^^^^^^
```

A unique character set or a call without an argument is accepted.

```py

# OK
''.strip('Hi')

# OK
''.strip()

```

Repeated backslashes are detected across escaped and raw spellings
([#15968](https://github.com/astral-sh/ruff/issues/15968)).

```py


# error: 10 [bad-str-strip-call] "String `strip` call contains duplicate characters"
''.strip('\\b\\x09')
# error: 10 [bad-str-strip-call] "String `strip` call contains duplicate characters"
''.strip(r'\b\x09')
# error: 10 [bad-str-strip-call] "String `strip` call contains duplicate characters"
''.strip('\\\x5C')
```

Ruff also recognizes receivers bound to byte or string values.

```py

b = b''
# snapshot: bad-str-strip-call
b.strip(b'//')

foo: str = ""; bar: bytes = b""
# snapshot: bad-str-strip-call
foo.rstrip("//")
# snapshot: bad-str-strip-call
bar.lstrip(b"//")
```

```snapshot
error[PLE1310]: String `strip` call contains duplicate characters
  --> src/mdtest_snippet.py:83:9
   |
83 | b.strip(b'//')
   |         ^^^^^


error[PLE1310]: String `rstrip` call contains duplicate characters (did you mean `removesuffix`?)
  --> src/mdtest_snippet.py:87:12
   |
87 | foo.rstrip("//")
   |            ^^^^


error[PLE1310]: String `lstrip` call contains duplicate characters (did you mean `removeprefix`?)
  --> src/mdtest_snippet.py:89:12
   |
89 | bar.lstrip(b"//")
   |            ^^^^^
```

Mismatched argument types, unique escapes, extra or missing arguments, nonliteral arguments, and
unrelated methods are accepted.

```py


b"".strip("//")
"".strip(b"//")

'\\test'.strip('\\')

"".strip("//", foo)
b"".lstrip(b"//", foo = "bar")
"".rstrip()

"".strip(foo)
b"".strip(bar)

"".mobius_strip("")

```

<!-- fmt:on -->
