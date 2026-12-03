# `printf-string-formatting` (`UP031`)

```toml
target-version = "py315"
lint.select = ["UP031"]
```

## Percent format conversion

<!-- fmt:off -->

Ruff offers an unsafe `str.format` rewrite for supported percent-format expressions because
formatting semantics can differ.

```py
a, b, x, y = 1, 2, 3, 4

# snapshot: printf-string-formatting
print('%s %s' % (a, b))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
 --> src/mdtest_snippet.py:4:7
  |
4 | print('%s %s' % (a, b))
  |       ^^^^^^^^^^^^^^^^
help: Replace with format specifiers
  |
3 | # snapshot: printf-string-formatting
  - print('%s %s' % (a, b))
4 + print('{} {}'.format(a, b))
5 |
  |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print('%s%s' % (a, b))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
 --> src/mdtest_snippet.py:7:7
  |
7 | print('%s%s' % (a, b))
  |       ^^^^^^^^^^^^^^^
help: Replace with format specifiers
  |
6 | # snapshot: printf-string-formatting
  - print('%s%s' % (a, b))
7 + print('{}{}'.format(a, b))
8 |
  |
note: This is an unsafe fix and may change runtime behavior
```

An empty tuple of arguments can still produce a `format()` call.

```py

# snapshot: printf-string-formatting
print("trivial" % ())
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:10:7
   |
10 | print("trivial" % ())
   |       ^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
9  | # snapshot: printf-string-formatting
   - print("trivial" % ())
10 + print("trivial".format())
11 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%s" % ("simple",))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:13:7
   |
13 | print("%s" % ("simple",))
   |       ^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
12 | # snapshot: printf-string-formatting
   - print("%s" % ("simple",))
13 + print("{}".format("simple"))
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Nested percent-format expressions are reported separately.

```py

# snapshot: printf-string-formatting
# snapshot: printf-string-formatting
print("%s" % ("%s" % ("nested",),))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:17:7
   |
17 | print("%s" % ("%s" % ("nested",),))
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
16 | # snapshot: printf-string-formatting
   - print("%s" % ("%s" % ("nested",),))
17 + print("{}".format("%s" % ("nested",)))
18 |
   |
note: This is an unsafe fix and may change runtime behavior


error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:17:15
   |
17 | print("%s" % ("%s" % ("nested",),))
   |               ^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
16 | # snapshot: printf-string-formatting
   - print("%s" % ("%s" % ("nested",),))
17 + print("%s" % ("{}".format("nested"),))
18 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Literal percent signs and numeric format specifications are translated into the corresponding
format fields.

```py

# snapshot: printf-string-formatting
print("%s%% percent" % (15,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:20:7
   |
20 | print("%s%% percent" % (15,))
   |       ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
19 | # snapshot: printf-string-formatting
   - print("%s%% percent" % (15,))
20 + print("{}% percent".format(15))
21 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%f" % (15,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:23:7
   |
23 | print("%f" % (15,))
   |       ^^^^^^^^^^^^
help: Replace with format specifiers
   |
22 | # snapshot: printf-string-formatting
   - print("%f" % (15,))
23 + print("{:f}".format(15))
24 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%.f" % (15,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:26:7
   |
26 | print("%.f" % (15,))
   |       ^^^^^^^^^^^^^
help: Replace with format specifiers
   |
25 | # snapshot: printf-string-formatting
   - print("%.f" % (15,))
26 + print("{:.0f}".format(15))
27 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%.3f" % (15,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:29:7
   |
29 | print("%.3f" % (15,))
   |       ^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
28 | # snapshot: printf-string-formatting
   - print("%.3f" % (15,))
29 + print("{:.3f}".format(15))
30 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%3f" % (15,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:32:7
   |
32 | print("%3f" % (15,))
   |       ^^^^^^^^^^^^^
help: Replace with format specifiers
   |
31 | # snapshot: printf-string-formatting
   - print("%3f" % (15,))
32 + print("{:3f}".format(15))
33 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%-5f" % (5,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:35:7
   |
35 | print("%-5f" % (5,))
   |       ^^^^^^^^^^^^^
help: Replace with format specifiers
   |
34 | # snapshot: printf-string-formatting
   - print("%-5f" % (5,))
35 + print("{:<5f}".format(5))
36 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# error: 7 [printf-string-formatting] "Use format specifiers instead of percent format"
print("%9f" % (5,))
```

```py

# snapshot: printf-string-formatting
print("%#o" % (123,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:41:7
   |
41 | print("%#o" % (123,))
   |       ^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
40 | # snapshot: printf-string-formatting
   - print("%#o" % (123,))
41 + print("{:#o}".format(123))
42 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Braces already present in the format string are escaped.

```py

# snapshot: printf-string-formatting
print("brace {} %s" % (1,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:44:7
   |
44 | print("brace {} %s" % (1,))
   |       ^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
43 | # snapshot: printf-string-formatting
   - print("brace {} %s" % (1,))
44 + print("brace {{}} {}".format(1))
45 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Implicitly concatenated format strings can be rewritten while preserving the surrounding expression.

```py

print((
    # snapshot: printf-string-formatting
    "foo %s "
    "bar %s" % (x, y)
))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:48:5
   |
48 | /     "foo %s "
49 | |     "bar %s" % (x, y)
   | |_____________________^
help: Replace with format specifiers
   |
47 |     # snapshot: printf-string-formatting
   -     "foo %s "
   -     "bar %s" % (x, y)
48 +     "foo {} "
49 +     "bar {}".format(x, y)
50 | ))
   |
note: This is an unsafe fix and may change runtime behavior
```

The rewrite also handles unusual indentation and a trailing comma in the argument tuple.

```py

print(
  # snapshot: printf-string-formatting
  "%s" % (
    "trailing comma",
        )
)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:54:3
   |
54 | /   "%s" % (
55 | |     "trailing comma",
56 | |         )
   | |_________^
help: Replace with format specifiers
   |
53 |   # snapshot: printf-string-formatting
   -   "%s" % (
54 +   "{}".format(
55 |     "trailing comma",
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("foo %s " % (x,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:60:7
   |
60 | print("foo %s " % (x,))
   |       ^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
59 | # snapshot: printf-string-formatting
   - print("foo %s " % (x,))
60 + print("foo {} ".format(x))
61 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Named fields become keyword arguments to `format()`.

```py

# snapshot: printf-string-formatting
print("%(k)s" % {"k": "v"})
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:63:7
   |
63 | print("%(k)s" % {"k": "v"})
   |       ^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
62 | # snapshot: printf-string-formatting
   - print("%(k)s" % {"k": "v"})
63 + print("{k}".format(k="v"))
64 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A multiline mapping keeps the original four-space indentation in its rewritten keyword arguments.

```py

# snapshot: printf-string-formatting
print("%(k)s" % {
    "k": "v",
    "i": "j"
})
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:66:7
   |
66 |   print("%(k)s" % {
   |  _______^
67 | |     "k": "v",
68 | |     "i": "j"
69 | | })
   | |_^
help: Replace with format specifiers
   |
65 | # snapshot: printf-string-formatting
   - print("%(k)s" % {
   -     "k": "v",
   -     "i": "j"
   - })
66 + print("{k}".format(
67 +     k="v",
68 +     i="j",
69 + ))
70 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%(to_list)s" % {"to_list": []})
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:72:7
   |
72 | print("%(to_list)s" % {"to_list": []})
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
71 | # snapshot: printf-string-formatting
   - print("%(to_list)s" % {"to_list": []})
72 + print("{to_list}".format(to_list=[]))
73 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%(k)s" % {"k": "v", "i": 1, "j": []})
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:75:7
   |
75 | print("%(k)s" % {"k": "v", "i": 1, "j": []})
   |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
74 | # snapshot: printf-string-formatting
   - print("%(k)s" % {"k": "v", "i": 1, "j": []})
75 + print("{k}".format(k="v", i=1, j=[]))
76 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%(ab)s" % {"a" "b": 1})
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:78:7
   |
78 | print("%(ab)s" % {"a" "b": 1})
   |       ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
77 | # snapshot: printf-string-formatting
   - print("%(ab)s" % {"a" "b": 1})
78 + print("{ab}".format(ab=1))
79 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%(a)s" % {"a"  :  1})
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:81:7
   |
81 | print("%(a)s" % {"a"  :  1})
   |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
80 | # snapshot: printf-string-formatting
   - print("%(a)s" % {"a"  :  1})
81 + print("{a}".format(a=1))
82 |
   |
note: This is an unsafe fix and may change runtime behavior
```

Named formatting can occur inside concatenated strings or use a dictionary expansion.

```py


print(
    # snapshot: printf-string-formatting
    "foo %(foo)s "
    "bar %(bar)s" % {"foo": x, "bar": y}
)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:86:5
   |
86 | /     "foo %(foo)s "
87 | |     "bar %(bar)s" % {"foo": x, "bar": y}
   | |________________________________________^
help: Replace with format specifiers
   |
85 |     # snapshot: printf-string-formatting
   -     "foo %(foo)s "
   -     "bar %(bar)s" % {"foo": x, "bar": y}
86 +     "foo {foo} "
87 +     "bar {bar}".format(foo=x, bar=y)
88 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

bar = {"bar": y}
print(
    # snapshot: printf-string-formatting
    "foo %(foo)s "
    "bar %(bar)s" % {"foo": x, **bar}
)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:93:5
   |
93 | /     "foo %(foo)s "
94 | |     "bar %(bar)s" % {"foo": x, **bar}
   | |_____________________________________^
help: Replace with format specifiers
   |
92 |     # snapshot: printf-string-formatting
   -     "foo %(foo)s "
   -     "bar %(bar)s" % {"foo": x, **bar}
93 +     "foo {foo} "
94 +     "bar {bar}".format(foo=x, **bar)
95 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

Unicode character-name escapes remain unchanged in the resulting format string.

```py

# snapshot: printf-string-formatting
print("%s \N{snowman}" % (a,))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
  --> src/mdtest_snippet.py:98:7
   |
98 | print("%s \N{snowman}" % (a,))
   |       ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
   |
97 | # snapshot: printf-string-formatting
   - print("%s \N{snowman}" % (a,))
98 + print("{} \N{snowman}".format(a))
99 |
   |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%(foo)s \N{snowman}" % {"foo": 1})
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:101:7
    |
101 | print("%(foo)s \N{snowman}" % {"foo": 1})
    |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
100 | # snapshot: printf-string-formatting
    - print("%(foo)s \N{snowman}" % {"foo": 1})
101 + print("{foo} \N{snowman}".format(foo=1))
102 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print(("foo %s " "bar %s") % (x, y))
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:104:7
    |
104 | print(("foo %s " "bar %s") % (x, y))
    |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
103 | # snapshot: printf-string-formatting
    - print(("foo %s " "bar %s") % (x, y))
104 + print(("foo {} " "bar {}").format(x, y))
105 |
    |
note: This is an unsafe fix and may change runtime behavior
```

A single value may be a literal, f-string, name, attribute, or subscript.

```py

# snapshot: printf-string-formatting
print('Hello %s' % "World")
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:107:7
    |
107 | print('Hello %s' % "World")
    |       ^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
106 | # snapshot: printf-string-formatting
    - print('Hello %s' % "World")
107 + print('Hello {}'.format("World"))
108 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print('Hello %s' % f"World")
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:109:7
    |
109 | print('Hello %s' % f"World")
    |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
108 | # snapshot: printf-string-formatting
    - print('Hello %s' % f"World")
109 + print('Hello {}'.format(f"World"))
110 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print('Hello %s (%s)' % bar)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:111:7
    |
111 | print('Hello %s (%s)' % bar)
    |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
110 | # snapshot: printf-string-formatting
    - print('Hello %s (%s)' % bar)
111 + print('Hello {} ({})'.format(*bar))
112 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print('Hello %s (%s)' % bar.baz)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:113:7
    |
113 | print('Hello %s (%s)' % bar.baz)
    |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
112 | # snapshot: printf-string-formatting
    - print('Hello %s (%s)' % bar.baz)
113 + print('Hello {} ({})'.format(*bar.baz))
114 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print('Hello %s (%s)' % bar['bop'])
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:115:7
    |
115 | print('Hello %s (%s)' % bar['bop'])
    |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
114 | # snapshot: printf-string-formatting
    - print('Hello %s (%s)' % bar['bop'])
115 + print('Hello {} ({})'.format(*bar['bop']))
116 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print('Hello %(arg)s' % bar)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:117:7
    |
117 | print('Hello %(arg)s' % bar)
    |       ^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
116 | # snapshot: printf-string-formatting
    - print('Hello %(arg)s' % bar)
117 + print('Hello {arg}'.format(**bar))
118 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print('Hello %(arg)s' % bar.baz)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:119:7
    |
119 | print('Hello %(arg)s' % bar.baz)
    |       ^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
118 | # snapshot: printf-string-formatting
    - print('Hello %(arg)s' % bar.baz)
119 + print('Hello {arg}'.format(**bar.baz))
120 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print('Hello %(arg)s' % bar['bop'])
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:121:7
    |
121 | print('Hello %(arg)s' % bar['bop'])
    |       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
120 | # snapshot: printf-string-formatting
    - print('Hello %(arg)s' % bar['bop'])
121 + print('Hello {arg}'.format(**bar['bop']))
122 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Parenthesized percent-format expressions are handled even when the operator appears on its own line.

```py

# snapshot: printf-string-formatting
(
    "foo %s "
    "bar %s"
) % (x, y)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:124:1
    |
124 | / (
125 | |     "foo %s "
126 | |     "bar %s"
127 | | ) % (x, y)
    | |__________^
help: Replace with format specifiers
    |
124 | (
    -     "foo %s "
    -     "bar %s"
    - ) % (x, y)
125 +     "foo {} "
126 +     "bar {}"
127 + ).format(x, y)
128 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
(
    "foo %(foo)s "
    "bar %(bar)s"
) % {"foo": x, "bar": y}
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:130:1
    |
130 | / (
131 | |     "foo %(foo)s "
132 | |     "bar %(bar)s"
133 | | ) % {"foo": x, "bar": y}
    | |________________________^
help: Replace with format specifiers
    |
130 | (
    -     "foo %(foo)s "
    -     "bar %(bar)s"
    - ) % {"foo": x, "bar": y}
131 +     "foo {foo} "
132 +     "bar {bar}"
133 + ).format(foo=x, bar=y)
134 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py

(
    # snapshot: printf-string-formatting
    """foo %s"""
    % (x,)
)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:137:5
    |
137 | /     """foo %s"""
138 | |     % (x,)
    | |__________^
help: Replace with format specifiers
    |
136 |     # snapshot: printf-string-formatting
    -     """foo %s"""
    -     % (x,)
137 +     """foo {}""".format(x)
138 | )
    |
note: This is an unsafe fix and may change runtime behavior
```

```py

(
    # snapshot: printf-string-formatting
    """
    foo %s
    """
    % (x,)
)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:143:5
    |
143 | /     """
144 | |     foo %s
145 | |     """
146 | |     % (x,)
    | |__________^
help: Replace with format specifiers
    |
143 |     """
    -     foo %s
    -     """
    -     % (x,)
144 +     foo {}
145 +     """.format(x)
146 | )
    |
note: This is an unsafe fix and may change runtime behavior
```

Comments in the arguments remain part of the unsafe rewrite.

```py

# snapshot: printf-string-formatting
"%s" % (
    x,  # comment
)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:150:1
    |
150 | / "%s" % (
151 | |     x,  # comment
152 | | )
    | |_^
help: Replace with format specifiers
    |
149 | # snapshot: printf-string-formatting
    - "%s" % (
150 + "{}".format(
151 |     x,  # comment
    |
note: This is an unsafe fix and may change runtime behavior
```

A multiline argument tuple retains its comments and formatting.

```py


# snapshot: printf-string-formatting
path = "%s-%s-%s.pem" % (
    safe_domain_name(cn), # common name, which should be filename safe because it is IDNA-encoded, but in case of a malformed cert make sure it's ok to use as a filename
    cert.not_valid_after.date().isoformat().replace("-", ""), # expiration date
    hexlify(cert.fingerprint(hashes.SHA256())).decode("ascii")[0:8], # fingerprint prefix
)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:156:8
    |
156 |   path = "%s-%s-%s.pem" % (
    |  ________^
157 | |     safe_domain_name(cn), # common name, which should be filename safe because it is IDNA-encoded, but in case of a malformed cert …
158 | |     cert.not_valid_after.date().isoformat().replace("-", ""), # expiration date
159 | |     hexlify(cert.fingerprint(hashes.SHA256())).decode("ascii")[0:8], # fingerprint prefix
160 | | )
    | |_^
help: Replace with format specifiers
    |
155 | # snapshot: printf-string-formatting
    - path = "%s-%s-%s.pem" % (
156 + path = "{}-{}-{}.pem".format(
157 |     safe_domain_name(cn), # common name, which should be filename safe because it is IDNA-encoded, but in case of a malformed cert make sure it's ok to use as a filename
    |
note: This is an unsafe fix and may change runtime behavior
```

Standalone expressions using a value, attribute, or subscript can also receive an unsafe fix.

```py

# snapshot: printf-string-formatting
'Hello %s' % bar
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:163:1
    |
163 | 'Hello %s' % bar
    | ^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
162 | # snapshot: printf-string-formatting
    - 'Hello %s' % bar
163 + 'Hello {}'.format(bar)
164 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
'Hello %s' % bar.baz
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:166:1
    |
166 | 'Hello %s' % bar.baz
    | ^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
165 | # snapshot: printf-string-formatting
    - 'Hello %s' % bar.baz
166 + 'Hello {}'.format(bar.baz)
167 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
'Hello %s' % bar['bop']
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:169:1
    |
169 | 'Hello %s' % bar['bop']
    | ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
168 | # snapshot: printf-string-formatting
    - 'Hello %s' % bar['bop']
169 + 'Hello {}'.format(bar['bop'])
170 |
    |
note: This is an unsafe fix and may change runtime behavior
```

An invalid quoted type annotation containing a percent expression is handled without a panic
([#11736](https://github.com/astral-sh/ruff/issues/11736)).

```py

# snapshot: printf-string-formatting
x: "'%s + %s' % (1, 2)"
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:172:5
    |
172 | x: "'%s + %s' % (1, 2)"
    |     ^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
171 | # snapshot: printf-string-formatting
    - x: "'%s + %s' % (1, 2)"
172 + x: "'{} + {}'.format(1, 2)"
173 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Hexadecimal precision and zero-padding are preserved in the generated format specification
([#12421](https://github.com/astral-sh/ruff/issues/12421)).

```py

# snapshot: printf-string-formatting
print("%.2X" % 1)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:175:7
    |
175 | print("%.2X" % 1)
    |       ^^^^^^^^^^
help: Replace with format specifiers
    |
174 | # snapshot: printf-string-formatting
    - print("%.2X" % 1)
175 + print("{:02X}".format(1))
176 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print("%.02X" % 1)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:177:7
    |
177 | print("%.02X" % 1)
    |       ^^^^^^^^^^^
help: Replace with format specifiers
    |
176 | # snapshot: printf-string-formatting
    - print("%.02X" % 1)
177 + print("{:02X}".format(1))
178 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print("%02X" % 1)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:179:7
    |
179 | print("%02X" % 1)
    |       ^^^^^^^^^^
help: Replace with format specifiers
    |
178 | # snapshot: printf-string-formatting
    - print("%02X" % 1)
179 + print("{:02X}".format(1))
180 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print("%.00002X" % 1)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:181:7
    |
181 | print("%.00002X" % 1)
    |       ^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
180 | # snapshot: printf-string-formatting
    - print("%.00002X" % 1)
181 + print("{:02X}".format(1))
182 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
print("%.20X" % 1)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:183:7
    |
183 | print("%.20X" % 1)
    |       ^^^^^^^^^^^
help: Replace with format specifiers
    |
182 | # snapshot: printf-string-formatting
    - print("%.20X" % 1)
183 + print("{:020X}".format(1))
184 |
    |
note: This is an unsafe fix and may change runtime behavior
```

```py

# snapshot: printf-string-formatting
print("%2X" % 1)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:186:7
    |
186 | print("%2X" % 1)
    |       ^^^^^^^^^
help: Replace with format specifiers
    |
185 | # snapshot: printf-string-formatting
    - print("%2X" % 1)
186 + print("{:2X}".format(1))
187 |
    |
note: This is an unsafe fix and may change runtime behavior
```

Ruff reports some complex or unsupported format expressions without offering a fix.

```py


# snapshot: printf-string-formatting
"%d.%d" % (a, b)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:190:1
    |
190 | "%d.%d" % (a, b)
    | ^^^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%*s" % (5, "hi")
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:193:1
    |
193 | "%*s" % (5, "hi")
    | ^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%d" % (flt,)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:196:1
    |
196 | "%d" % (flt,)
    | ^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%c" % (some_string,)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:199:1
    |
199 | "%c" % (some_string,)
    | ^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%.2r" % (1.25)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:202:1
    |
202 | "%.2r" % (1.25)
    | ^^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%.*s" % (5, "hi")
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:205:1
    |
205 | "%.*s" % (5, "hi")
    | ^^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%i" % (flt,)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:208:1
    |
208 | "%i" % (flt,)
    | ^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%()s" % {"": "empty"}
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:211:1
    |
211 | "%()s" % {"": "empty"}
    | ^^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%s" % {"k": "v"}
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:214:1
    |
214 | "%s" % {"k": "v"}
    | ^^^^
help: Replace with format specifiers
```

```py

# error: 1 [printf-string-formatting] "Use format specifiers instead of percent format"
"%()s" % {"": "bar"}
```

```py

# snapshot: printf-string-formatting
"%(1)s" % {"1": "bar"}
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:220:1
    |
220 | "%(1)s" % {"1": "bar"}
    | ^^^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%(a)s" % {"a": 1, "a": 2}
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:223:1
    |
223 | "%(a)s" % {"a": 1, "a": 2}
    | ^^^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%(1)s" % {1: 2, "1": 2}
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:226:1
    |
226 | "%(1)s" % {1: 2, "1": 2}
    | ^^^^^^^
help: Replace with format specifiers
```

```py

# snapshot: printf-string-formatting
"%(and)s" % {"and": 2}
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:229:1
    |
229 | "%(and)s" % {"and": 2}
    | ^^^^^^^^^
help: Replace with format specifiers
```

Parentheses around a format string are kept exactly once.

```py

# snapshot: printf-string-formatting
(("%s")) % (x,)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:232:1
    |
232 | (("%s")) % (x,)
    | ^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
231 | # snapshot: printf-string-formatting
    - (("%s")) % (x,)
232 + (("{}")).format(x)
233 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
((("%s" "%s"))) % (x, y)
```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:234:1
    |
234 | ((("%s" "%s"))) % (x, y)
    | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with format specifiers
    |
233 | # snapshot: printf-string-formatting
    - ((("%s" "%s"))) % (x, y)
234 + ((("{}" "{}"))).format(x, y)
235 | # snapshot: printf-string-formatting
    |
note: This is an unsafe fix and may change runtime behavior
```

```py
# snapshot: printf-string-formatting
(  # comment
    "%s"
) % (x,)

```

```snapshot
error[UP031]: Use format specifiers instead of percent format
   --> src/mdtest_snippet.py:236:1
    |
236 | / (  # comment
237 | |     "%s"
238 | | ) % (x,)
    | |________^
help: Replace with format specifiers
    |
236 | (  # comment
    -     "%s"
    - ) % (x,)
237 +     "{}"
238 + ).format(x)
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Unsupported percent operations

The rule leaves byte-string formatting, incomplete percent fields, arithmetic modulo, and a
percent-format example embedded in another string unchanged.

<!-- fmt:off -->

```py
# OK
b"%s" % (b"bytestring",)

"%4%" % ()

i % 3

pytest.param('"%8s" % (None,)', id="unsafe width-string conversion"),

```

<!-- fmt:on -->
