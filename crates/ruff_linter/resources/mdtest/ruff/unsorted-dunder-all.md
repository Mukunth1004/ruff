# `unsorted-dunder-all` (`RUF022`)

```toml
target-version = "py315"
lint.select = ["RUF022"]
```

## Unsorted exports

<!-- fmt:off -->

Ruff reports unsorted module-level `__all__` assignments and additions. The fix leaves a trailing
comment outside the literal unchanged.

```py

# snapshot: unsorted-dunder-all
__all__ = ["d", "c", "b", "a"]  # a comment that is untouched
# snapshot: unsorted-dunder-all
__all__ += ["foo", "bar", "antipasti"]
# snapshot: unsorted-dunder-all
__all__ = ("d", "c", "b", "a")

```

```snapshot
error[RUF022]: `__all__` is not sorted
 --> src/mdtest_snippet.py:3:11
  |
3 | __all__ = ["d", "c", "b", "a"]  # a comment that is untouched
  |           ^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
  |
2 | # snapshot: unsorted-dunder-all
  - __all__ = ["d", "c", "b", "a"]  # a comment that is untouched
3 + __all__ = ["a", "b", "c", "d"]  # a comment that is untouched
4 | # snapshot: unsorted-dunder-all
  |


error[RUF022]: `__all__` is not sorted
 --> src/mdtest_snippet.py:5:12
  |
5 | __all__ += ["foo", "bar", "antipasti"]
  |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
  |
4 | # snapshot: unsorted-dunder-all
  - __all__ += ["foo", "bar", "antipasti"]
5 + __all__ += ["antipasti", "bar", "foo"]
6 | # snapshot: unsorted-dunder-all
  |


error[RUF022]: `__all__` is not sorted
 --> src/mdtest_snippet.py:7:11
  |
7 | __all__ = ("d", "c", "b", "a")
  |           ^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
  |
6 | # snapshot: unsorted-dunder-all
  - __all__ = ("d", "c", "b", "a")
7 + __all__ = ("a", "b", "c", "d")
8 |
  |
```

Element quote style is retained, while unnecessary parentheses around an element are removed.

```py
# snapshot: unsorted-dunder-all
__all__: list = ['b', "c", ((('a')))]
```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:10:17
   |
10 | __all__: list = ['b', "c", ((('a')))]
   |                 ^^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
9  | # snapshot: unsorted-dunder-all
   - __all__: list = ['b', "c", ((('a')))]
10 + __all__: list = ['a', 'b', "c"]
11 | # snapshot: unsorted-dunder-all
   |
```

A trailing comma is removed from a single-line tuple.

```py
# snapshot: unsorted-dunder-all
__all__: tuple = ("b", "c", "a",)
```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:12:18
   |
12 | __all__: tuple = ("b", "c", "a",)
   |                  ^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
11 | # snapshot: unsorted-dunder-all
   - __all__: tuple = ("b", "c", "a",)
12 + __all__: tuple = ("a", "b", "c")
13 |
   |
```

Assignments in module-level conditionals are checked, including an implicit tuple.

```py

if bool():
    # snapshot: unsorted-dunder-all
    __all__ += ("x", "m", "a", "s")
else:
    # snapshot: unsorted-dunder-all
    __all__ += "foo3", "foo2", "foo1"  # NB: an implicit tuple (without parens)

```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:16:16
   |
16 |     __all__ += ("x", "m", "a", "s")
   |                ^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
15 |     # snapshot: unsorted-dunder-all
   -     __all__ += ("x", "m", "a", "s")
16 +     __all__ += ("a", "m", "s", "x")
17 | else:
   |


error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:19:16
   |
19 |     __all__ += "foo3", "foo2", "foo1"  # NB: an implicit tuple (without parens)
   |                ^^^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
18 |     # snapshot: unsorted-dunder-all
   -     __all__ += "foo3", "foo2", "foo1"  # NB: an implicit tuple (without parens)
19 +     __all__ += "foo1", "foo2", "foo3"  # NB: an implicit tuple (without parens)
20 |
   |
```

Annotated assignments and unparenthesized tuples are sorted too.

```py
# snapshot: unsorted-dunder-all
__all__: list[str] = ["the", "three", "little", "pigs"]

# snapshot: unsorted-dunder-all
__all__ = ("parenthesized_item"), "in", ("an_unparenthesized_tuple")
```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:22:22
   |
22 | __all__: list[str] = ["the", "three", "little", "pigs"]
   |                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
21 | # snapshot: unsorted-dunder-all
   - __all__: list[str] = ["the", "three", "little", "pigs"]
22 + __all__: list[str] = ["little", "pigs", "the", "three"]
23 |
   |


error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:25:11
   |
25 | __all__ = ("parenthesized_item"), "in", ("an_unparenthesized_tuple")
   |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
24 | # snapshot: unsorted-dunder-all
   - __all__ = ("parenthesized_item"), "in", ("an_unparenthesized_tuple")
25 + __all__ = "an_unparenthesized_tuple", "in", "parenthesized_item"
26 | # snapshot: unsorted-dunder-all
   |
```

The list or tuple supplied to `__all__.extend` is sorted, including when the argument has extra
parentheses.

```py
# snapshot: unsorted-dunder-all
__all__.extend(["foo", "bar"])
# snapshot: unsorted-dunder-all
__all__.extend(("foo", "bar"))
# snapshot: unsorted-dunder-all
__all__.extend((((["foo", "bar"]))))

```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:27:16
   |
27 | __all__.extend(["foo", "bar"])
   |                ^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
26 | # snapshot: unsorted-dunder-all
   - __all__.extend(["foo", "bar"])
27 + __all__.extend(["bar", "foo"])
28 | # snapshot: unsorted-dunder-all
   |


error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:29:16
   |
29 | __all__.extend(("foo", "bar"))
   |                ^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
28 | # snapshot: unsorted-dunder-all
   - __all__.extend(("foo", "bar"))
29 + __all__.extend(("bar", "foo"))
30 | # snapshot: unsorted-dunder-all
   |


error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:31:19
   |
31 | __all__.extend((((["foo", "bar"]))))
   |                   ^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
   |
30 | # snapshot: unsorted-dunder-all
   - __all__.extend((((["foo", "bar"]))))
31 + __all__.extend((((["bar", "foo"]))))
32 |
   |
```

In a multiline list, comments remain attached to the elements they describe.

```py
# snapshot: unsorted-dunder-all
__all__ = [
    "d",
    "c",  # a comment regarding 'c'
    "b",
    # a comment regarding 'a':
    "a"
]

```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:34:11
   |
34 |   __all__ = [
   |  ___________^
35 | |     "d",
36 | |     "c",  # a comment regarding 'c'
37 | |     "b",
38 | |     # a comment regarding 'a':
39 | |     "a"
40 | | ]
   | |_^
help: Apply an isort-style sorting to `__all__`
   |
34 | __all__ = [
   -     "d",
35 +     # a comment regarding 'a':
36 +     "a",
37 +     "b",
38 |     "c",  # a comment regarding 'c'
   -     "b",
   -     # a comment regarding 'a':
   -     "a"
39 +     "d"
40 | ]
   |
note: This is an unsafe fix and may change runtime behavior
```

Sorting follows isort-style groups: uppercase constants first, then class names, then lowercase
names.

```py
# snapshot: unsorted-dunder-all
__all__ = [
    "APRIL",
    "AUGUST",
    "Calendar",
    "DECEMBER",
    "Day",
    "FEBRUARY",
    "FRIDAY",
    "HTMLCalendar",
    "IllegalMonthError",
    "JANUARY",
    "JULY",
    "JUNE",
    "LocaleHTMLCalendar",
    "MARCH",
    "MAY",
    "MONDAY",
    "Month",
    "NOVEMBER",
    "OCTOBER",
    "SATURDAY",
    "SEPTEMBER",
    "SUNDAY",
    "THURSDAY",
    "TUESDAY",
    "TextCalendar",
    "WEDNESDAY",
    "calendar",
    "timegm",
    "weekday",
    "weekheader"]

```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:43:11
   |
43 |   __all__ = [
   |  ___________^
44 | |     "APRIL",
45 | |     "AUGUST",
46 | |     "Calendar",
47 | |     "DECEMBER",
48 | |     "Day",
49 | |     "FEBRUARY",
50 | |     "FRIDAY",
51 | |     "HTMLCalendar",
52 | |     "IllegalMonthError",
53 | |     "JANUARY",
54 | |     "JULY",
55 | |     "JUNE",
56 | |     "LocaleHTMLCalendar",
57 | |     "MARCH",
58 | |     "MAY",
59 | |     "MONDAY",
60 | |     "Month",
61 | |     "NOVEMBER",
62 | |     "OCTOBER",
63 | |     "SATURDAY",
64 | |     "SEPTEMBER",
65 | |     "SUNDAY",
66 | |     "THURSDAY",
67 | |     "TUESDAY",
68 | |     "TextCalendar",
69 | |     "WEDNESDAY",
70 | |     "calendar",
71 | |     "timegm",
72 | |     "weekday",
73 | |     "weekheader"]
   | |_________________^
help: Apply an isort-style sorting to `__all__`
   |
45 |     "AUGUST",
   -     "Calendar",
46 |     "DECEMBER",
   -     "Day",
47 |     "FEBRUARY",
48 |     "FRIDAY",
   -     "HTMLCalendar",
   -     "IllegalMonthError",
49 |     "JANUARY",
50 |     "JULY",
51 |     "JUNE",
   -     "LocaleHTMLCalendar",
52 |     "MARCH",
53 |     "MAY",
54 |     "MONDAY",
   -     "Month",
55 |     "NOVEMBER",
--------------------------------------------------------------------------------
61 |     "TUESDAY",
   -     "TextCalendar",
62 |     "WEDNESDAY",
63 +     "Calendar",
64 +     "Day",
65 +     "HTMLCalendar",
66 +     "IllegalMonthError",
67 +     "LocaleHTMLCalendar",
68 +     "Month",
69 +     "TextCalendar",
70 |     "calendar",
71 |     "timegm",
72 |     "weekday",
   -     "weekheader"]
73 +     "weekheader",
74 + ]
75 |
   |
```

The fix sorts a multiline list while preserving comments around its opening delimiter, entries, and
closing delimiter.

```py
# snapshot: unsorted-dunder-all
__all__ = [  # comment0
    # comment1
    # comment2
    "dx", "cx", "bx", "ax"  # comment3
    # comment4
    # comment5
    # comment6
]  # comment7

```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:76:11
   |
76 |   __all__ = [  # comment0
   |  ___________^
77 | |     # comment1
78 | |     # comment2
79 | |     "dx", "cx", "bx", "ax"  # comment3
80 | |     # comment4
81 | |     # comment5
82 | |     # comment6
83 | | ]  # comment7
   | |_^
help: Apply an isort-style sorting to `__all__`
   |
76 | __all__ = [  # comment0
77 +     "ax",
78 +     "bx",
79 +     "cx",
80 |     # comment1
81 |     # comment2
   -     "dx", "cx", "bx", "ax"  # comment3
82 +     "dx"  # comment3
83 |     # comment4
   |
note: This is an unsafe fix and may change runtime behavior
```

A long, compact export list is sorted and reformatted with the established indentation.

```py
# snapshot: unsorted-dunder-all
__all__ = ["register", "lookup", "open", "EncodedFile", "BOM", "BOM_BE",
           "BOM_LE", "BOM32_BE", "BOM32_LE", "BOM64_BE", "BOM64_LE",
           "BOM_UTF8", "BOM_UTF16", "BOM_UTF16_LE", "BOM_UTF16_BE",
           "BOM_UTF32", "BOM_UTF32_LE", "BOM_UTF32_BE",
           "CodecInfo", "Codec", "IncrementalEncoder", "IncrementalDecoder",
           "StreamReader", "StreamWriter",
           "StreamReaderWriter", "StreamRecoder",
           "getencoder", "getdecoder", "getincrementalencoder",
           "getincrementaldecoder", "getreader", "getwriter",
           "encode", "decode", "iterencode", "iterdecode",
           "strict_errors", "ignore_errors", "replace_errors",
           "xmlcharrefreplace_errors",
           "backslashreplace_errors", "namereplace_errors",
           "register_error", "lookup_error"]

```

```snapshot
error[RUF022]: `__all__` is not sorted
  --> src/mdtest_snippet.py:86:11
   |
86 |   __all__ = ["register", "lookup", "open", "EncodedFile", "BOM", "BOM_BE",
   |  ___________^
87 | |            "BOM_LE", "BOM32_BE", "BOM32_LE", "BOM64_BE", "BOM64_LE",
88 | |            "BOM_UTF8", "BOM_UTF16", "BOM_UTF16_LE", "BOM_UTF16_BE",
89 | |            "BOM_UTF32", "BOM_UTF32_LE", "BOM_UTF32_BE",
90 | |            "CodecInfo", "Codec", "IncrementalEncoder", "IncrementalDecoder",
91 | |            "StreamReader", "StreamWriter",
92 | |            "StreamReaderWriter", "StreamRecoder",
93 | |            "getencoder", "getdecoder", "getincrementalencoder",
94 | |            "getincrementaldecoder", "getreader", "getwriter",
95 | |            "encode", "decode", "iterencode", "iterdecode",
96 | |            "strict_errors", "ignore_errors", "replace_errors",
97 | |            "xmlcharrefreplace_errors",
98 | |            "backslashreplace_errors", "namereplace_errors",
99 | |            "register_error", "lookup_error"]
   | |____________________________________________^
help: Apply an isort-style sorting to `__all__`
    |
85  | # snapshot: unsorted-dunder-all
    - __all__ = ["register", "lookup", "open", "EncodedFile", "BOM", "BOM_BE",
    -            "BOM_LE", "BOM32_BE", "BOM32_LE", "BOM64_BE", "BOM64_LE",
    -            "BOM_UTF8", "BOM_UTF16", "BOM_UTF16_LE", "BOM_UTF16_BE",
    -            "BOM_UTF32", "BOM_UTF32_LE", "BOM_UTF32_BE",
    -            "CodecInfo", "Codec", "IncrementalEncoder", "IncrementalDecoder",
    -            "StreamReader", "StreamWriter",
    -            "StreamReaderWriter", "StreamRecoder",
    -            "getencoder", "getdecoder", "getincrementalencoder",
    -            "getincrementaldecoder", "getreader", "getwriter",
    -            "encode", "decode", "iterencode", "iterdecode",
    -            "strict_errors", "ignore_errors", "replace_errors",
    -            "xmlcharrefreplace_errors",
    -            "backslashreplace_errors", "namereplace_errors",
    -            "register_error", "lookup_error"]
86  + __all__ = [
87  +     "BOM",
88  +     "BOM32_BE",
89  +     "BOM32_LE",
90  +     "BOM64_BE",
91  +     "BOM64_LE",
92  +     "BOM_BE",
93  +     "BOM_LE",
94  +     "BOM_UTF8",
95  +     "BOM_UTF16",
96  +     "BOM_UTF16_BE",
97  +     "BOM_UTF16_LE",
98  +     "BOM_UTF32",
99  +     "BOM_UTF32_BE",
100 +     "BOM_UTF32_LE",
101 +     "Codec",
102 +     "CodecInfo",
103 +     "EncodedFile",
104 +     "IncrementalDecoder",
105 +     "IncrementalEncoder",
106 +     "StreamReader",
107 +     "StreamReaderWriter",
108 +     "StreamRecoder",
109 +     "StreamWriter",
110 +     "backslashreplace_errors",
111 +     "decode",
112 +     "encode",
113 +     "getdecoder",
114 +     "getencoder",
115 +     "getincrementaldecoder",
116 +     "getincrementalencoder",
117 +     "getreader",
118 +     "getwriter",
119 +     "ignore_errors",
120 +     "iterdecode",
121 +     "iterencode",
122 +     "lookup",
123 +     "lookup_error",
124 +     "namereplace_errors",
125 +     "open",
126 +     "register",
127 +     "register_error",
128 +     "replace_errors",
129 +     "strict_errors",
130 +     "xmlcharrefreplace_errors",
131 + ]
132 |
    |
```

In an annotated tuple, comments remain attached to the entries they describe.

```py
# snapshot: unsorted-dunder-all
__all__: tuple[str, ...] = (  # a comment about the opening paren
    # multiline comment about "bbb" part 1
    # multiline comment about "bbb" part 2
    "bbb",
    # multiline comment about "aaa" part 1
    # multiline comment about "aaa" part 2
    "aaa",
)

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:102:28
    |
102 |   __all__: tuple[str, ...] = (  # a comment about the opening paren
    |  ____________________________^
103 | |     # multiline comment about "bbb" part 1
104 | |     # multiline comment about "bbb" part 2
105 | |     "bbb",
106 | |     # multiline comment about "aaa" part 1
107 | |     # multiline comment about "aaa" part 2
108 | |     "aaa",
109 | | )
    | |_^
help: Apply an isort-style sorting to `__all__`
    |
102 | __all__: tuple[str, ...] = (  # a comment about the opening paren
103 +     # multiline comment about "aaa" part 1
104 +     # multiline comment about "aaa" part 2
105 +     "aaa",
106 |     # multiline comment about "bbb" part 1
107 |     # multiline comment about "bbb" part 2
108 |     "bbb",
    -     # multiline comment about "aaa" part 1
    -     # multiline comment about "aaa" part 2
    -     "aaa",
109 | )
    |
note: This is an unsafe fix and may change runtime behavior
```

Export names use natural sorting rather than ordinary alphabetical sorting. When the tuple has no
trailing comma, the fix does not introduce one; the original spacing before entry comments is
retained.

```py
# snapshot: unsorted-dunder-all
__all__ = (
    "aadvark237",
    "aadvark10092",
    "aadvark174",         # the very long whitespace span before this comment is retained
    "aadvark532"                       # the even longer whitespace span before this comment is retained
)

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:112:11
    |
112 |   __all__ = (
    |  ___________^
113 | |     "aadvark237",
114 | |     "aadvark10092",
115 | |     "aadvark174",         # the very long whitespace span before this comment is retained
116 | |     "aadvark532"                       # the even longer whitespace span before this comment is retained
117 | | )
    | |_^
help: Apply an isort-style sorting to `__all__`
    |
112 | __all__ = (
113 +     "aadvark174",         # the very long whitespace span before this comment is retained
114 |     "aadvark237",
    -     "aadvark10092",
    -     "aadvark174",         # the very long whitespace span before this comment is retained
    -     "aadvark532"                       # the even longer whitespace span before this comment is retained
115 +     "aadvark532",                       # the even longer whitespace span before this comment is retained
116 +     "aadvark10092"
117 | )
    |
```

The fix also preserves comments on a tuple passed directly to `__all__.extend`.

```py
# snapshot: unsorted-dunder-all
__all__.extend((  # comment0
    # comment about foo
    "foo",  # comment about foo
    # comment about bar
    "bar"  # comment about bar
    # comment1
))  # comment2

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:120:16
    |
120 |   __all__.extend((  # comment0
    |  ________________^
121 | |     # comment about foo
122 | |     "foo",  # comment about foo
123 | |     # comment about bar
124 | |     "bar"  # comment about bar
125 | |     # comment1
126 | | ))  # comment2
    | |_^
help: Apply an isort-style sorting to `__all__`
    |
120 | __all__.extend((  # comment0
121 +     # comment about bar
122 +     "bar",  # comment about bar
123 |     # comment about foo
    -     "foo",  # comment about foo
    -     # comment about bar
    -     "bar"  # comment about bar
124 +     "foo"  # comment about foo
125 |     # comment1
    |
note: This is an unsafe fix and may change runtime behavior
```

A list passed directly to `__all__.extend` retains its entry and delimiter comments.

```py
# snapshot: unsorted-dunder-all
__all__.extend([  # comment0
    # comment about foo
    "foo",  # comment about foo
    # comment about bar
    "bar"  # comment about bar
    # comment1
])  # comment2

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:129:16
    |
129 |   __all__.extend([  # comment0
    |  ________________^
130 | |     # comment about foo
131 | |     "foo",  # comment about foo
132 | |     # comment about bar
133 | |     "bar"  # comment about bar
134 | |     # comment1
135 | | ])  # comment2
    | |_^
help: Apply an isort-style sorting to `__all__`
    |
129 | __all__.extend([  # comment0
130 +     # comment about bar
131 +     "bar",  # comment about bar
132 |     # comment about foo
    -     "foo",  # comment about foo
    -     # comment about bar
    -     "bar"  # comment about bar
133 +     "foo"  # comment about foo
134 |     # comment1
    |
note: This is an unsafe fix and may change runtime behavior
```

An unsorted export list remains sortable when its entries and comments use irregular indentation.

```py
# snapshot: unsorted-dunder-all
__all__ = ["Style", "Treeview",
           # Extensions
           "LabeledScale", "OptionMenu",
]

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:138:11
    |
138 |   __all__ = ["Style", "Treeview",
    |  ___________^
139 | |            # Extensions
140 | |            "LabeledScale", "OptionMenu",
141 | | ]
    | |_^
help: Apply an isort-style sorting to `__all__`
    |
137 | # snapshot: unsorted-dunder-all
    - __all__ = ["Style", "Treeview",
    -            # Extensions
    -            "LabeledScale", "OptionMenu",
138 + __all__ = [
139 +     # Extensions
140 +     "LabeledScale",
141 +     "OptionMenu",
142 +     "Style",
143 +     "Treeview",
144 | ]
    |
note: This is an unsafe fix and may change runtime behavior
```

The fix also restores ordinary indentation for a compact multiline list.

```py
# snapshot: unsorted-dunder-all
__all__ = ["Awaitable", "Coroutine",
           "AsyncIterable", "AsyncIterator", "AsyncGenerator",
           ]

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:144:11
    |
144 |   __all__ = ["Awaitable", "Coroutine",
    |  ___________^
145 | |            "AsyncIterable", "AsyncIterator", "AsyncGenerator",
146 | |            ]
    | |____________^
help: Apply an isort-style sorting to `__all__`
    |
143 | # snapshot: unsorted-dunder-all
    - __all__ = ["Awaitable", "Coroutine",
    -            "AsyncIterable", "AsyncIterator", "AsyncGenerator",
    -            ]
144 + __all__ = [
145 +     "AsyncGenerator",
146 +     "AsyncIterable",
147 +     "AsyncIterator",
148 +     "Awaitable",
149 +     "Coroutine",
150 + ]
151 |
    |
```

A closing delimiter at a different indentation is aligned by the fix.

```py
# snapshot: unsorted-dunder-all
__all__ = [
    "foo",
    "bar",
    "baz",
    ]

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:149:11
    |
149 |   __all__ = [
    |  ___________^
150 | |     "foo",
151 | |     "bar",
152 | |     "baz",
153 | |     ]
    | |_____^
help: Apply an isort-style sorting to `__all__`
    |
149 | __all__ = [
    -     "foo",
150 |     "bar",
151 |     "baz",
152 +     "foo",
153 |     ]
    |
```

A parenthesized item in a multiline tuple is reported without a fix.

```py
# snapshot: unsorted-dunder-all
__all__ = (
    "look",
    (
        "a_veeeeeeeeeeeeeeeeeeery_long_parenthesized_item"
    ),
)

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:156:11
    |
156 |   __all__ = (
    |  ___________^
157 | |     "look",
158 | |     (
159 | |         "a_veeeeeeeeeeeeeeeeeeery_long_parenthesized_item"
160 | |     ),
161 | | )
    | |_^
help: Apply an isort-style sorting to `__all__`
```

The same limitation applies to nested parentheses.

```py
# snapshot: unsorted-dunder-all
__all__ = (
    "b",
    ((
        "c"
    )),
    "a"
)

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:164:11
    |
164 |   __all__ = (
    |  ___________^
165 | |     "b",
166 | |     ((
167 | |         "c"
168 | |     )),
169 | |     "a"
170 | | )
    | |_^
help: Apply an isort-style sorting to `__all__`
```

Implicitly concatenated string items are reported without a fix.

```py
# snapshot: unsorted-dunder-all
__all__ = ("don't" "care" "about", "__all__" "with", "concatenated" "strings")

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:173:11
    |
173 | __all__ = ("don't" "care" "about", "__all__" "with", "concatenated" "strings")
    |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Apply an isort-style sorting to `__all__`
```

A multiline tuple keeps its trailing comma.

```py
# snapshot: unsorted-dunder-all
__all__ = (
    "loads",
    "dumps",)

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:176:11
    |
176 |   __all__ = (
    |  ___________^
177 | |     "loads",
178 | |     "dumps",)
    | |_____________^
help: Apply an isort-style sorting to `__all__`
    |
176 | __all__ = (
177 +     "dumps",
178 |     "loads",
    -     "dumps",)
179 + )
180 |
    |
```

A multiline list keeps a trailing comma as well.

```py
# snapshot: unsorted-dunder-all
__all__ = [
    "loads",
    "dumps"       ,     ]

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:181:11
    |
181 |   __all__ = [
    |  ___________^
182 | |     "loads",
183 | |     "dumps"       ,     ]
    | |_________________________^
help: Apply an isort-style sorting to `__all__`
    |
181 | __all__ = [
    -     "loads",
    -     "dumps"       ,     ]
182 +     "dumps",
183 +     "loads"       ,     ]
184 |
    |
```

Comments separated from the final entry and its comma remain in the sorted list.

```py
# snapshot: unsorted-dunder-all
__all__ = ['xp', 'yp',
                'canvas'

                # very strangely placed comment

                ,

                # another strangely placed comment
                ]

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:186:11
    |
186 |   __all__ = ['xp', 'yp',
    |  ___________^
187 | |                 'canvas'
188 | |
189 | |                 # very strangely placed comment
190 | |
191 | |                 ,
192 | |
193 | |                 # another strangely placed comment
194 | |                 ]
    | |_________________^
help: Apply an isort-style sorting to `__all__`
    |
185 | # snapshot: unsorted-dunder-all
    - __all__ = ['xp', 'yp',
    -                 'canvas'
186 + __all__ = [
187 +     'canvas',
188 +     'xp',
189 +     'yp'
190 |
    |
```

Comments between tuple entries and their commas are retained.

```py
# snapshot: unsorted-dunder-all
__all__ = (
    "foo"
    # strange comment 1
    ,
    # comment about bar
    "bar"
    # strange comment 2
    ,
)

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:197:11
    |
197 |   __all__ = (
    |  ___________^
198 | |     "foo"
199 | |     # strange comment 1
200 | |     ,
201 | |     # comment about bar
202 | |     "bar"
203 | |     # strange comment 2
204 | |     ,
205 | | )
    | |_^
help: Apply an isort-style sorting to `__all__`
    |
197 | __all__ = (
    -     "foo"
198 |     # strange comment 1
    -     ,
199 |     # comment about bar
    -     "bar"
200 +     "bar",
201 +     "foo"
202 |     # strange comment 2
    |
note: This is an unsafe fix and may change runtime behavior
```

Comments around the opening and closing delimiters, entries, and commas are retained in the
reordered tuple.

```py
# snapshot: unsorted-dunder-all
__all__ = (  # comment about the opening paren
    # multiline strange comment 0a
    # multiline strange comment 0b
    "foo"  # inline comment about foo
    # multiline strange comment 1a
    # multiline strange comment 1b
    ,  # comment about the comma??
    # comment about bar part a
    # comment about bar part b
    "bar"  # inline comment about bar
    # strange multiline comment comment 2a
    # strange multiline comment 2b
    ,
    # strange multiline comment 3a
    # strange multiline comment 3b
)  # comment about the closing paren

```

```snapshot
error[RUF022]: `__all__` is not sorted
   --> src/mdtest_snippet.py:208:11
    |
208 |   __all__ = (  # comment about the opening paren
    |  ___________^
209 | |     # multiline strange comment 0a
210 | |     # multiline strange comment 0b
211 | |     "foo"  # inline comment about foo
212 | |     # multiline strange comment 1a
213 | |     # multiline strange comment 1b
214 | |     ,  # comment about the comma??
215 | |     # comment about bar part a
216 | |     # comment about bar part b
217 | |     "bar"  # inline comment about bar
218 | |     # strange multiline comment comment 2a
219 | |     # strange multiline comment 2b
220 | |     ,
221 | |     # strange multiline comment 3a
222 | |     # strange multiline comment 3b
223 | | )  # comment about the closing paren
    | |_^
help: Apply an isort-style sorting to `__all__`
    |
208 | __all__ = (  # comment about the opening paren
    -     # multiline strange comment 0a
    -     # multiline strange comment 0b
    -     "foo"  # inline comment about foo
209 |     # multiline strange comment 1a
210 |     # multiline strange comment 1b
    -     ,  # comment about the comma??
211 +       # comment about the comma??
212 |     # comment about bar part a
213 |     # comment about bar part b
    -     "bar"  # inline comment about bar
214 +     "bar",  # inline comment about bar
215 +     # multiline strange comment 0a
216 +     # multiline strange comment 0b
217 +     "foo"  # inline comment about foo
218 |     # strange multiline comment comment 2a
    |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Accepted export declarations

<!-- fmt:off -->

Empty, single-item, and already sorted export sequences are accepted.

```py

__all__ = ()
__all__ = []
__all__ = ("single_item",)
__all__ = (
    "single_item_multiline",
)
__all__ = ["single_item",]
__all__ = ["single_item_no_trailing_comma"]
__all__ = [
    "single_item_multiline_no_trailing_comma"
]
__all__ = ("not_a_tuple_just_a_string")
__all__ = ["a", "b", "c", "d"]
__all__ += ["e", "f", "g"]
__all__ = ("a", "b", "c", "d")

```

Sorted additions inside conditionals are accepted.

```py
if bool():
    __all__ += ("e", "f", "g")
else:
    __all__ += ["alpha", "omega"]

```

An `__all__` binding inside a class is outside the module-level check.

```py
class IntroducesNonModuleScope:
    __all__ = ("b", "a", "e", "d")
    __all__ = ["b", "a", "e", "d"]
    __all__ += ["foo", "bar", "antipasti"]
    __all__.extend(["zebra", "giraffe", "antelope"])

```

Sets, dictionaries, non-string entries, and an effectively empty tuple are accepted.

```py
__all__ = {"look", "a", "set"}
__all__ = {"very": "strange", "not": "sorted", "we don't": "care"}
["not", "an", "assignment", "just", "an", "expression"]
__all__ = (9, 8, 7)
__all__ = (  # This is just an empty tuple,
    # but,
    # it's very well
)  # documented

```

Appending one name and extending by sorted names are accepted.

```py
__all__.append("foo")
__all__.extend(["bar", "foo"])
__all__.extend([
    "bar",  # comment0
    "foo"  # comment1
])
__all__.extend(("bar", "foo"))
__all__.extend(
    (
        "bar",
        "foo"
    )
)

```

Duplicate elements and their attached comments retain their order.

```py
__all__ = (
    "duplicate_element",  # comment1
    "duplicate_element",  # comment3
    "duplicate_element",  # comment2
    "duplicate_element",  # comment0
)

```

Other expressions and sequences containing nested non-string values are not reported.

```py
__all__ =[
    []
]
__all__ [
    ()
]
__all__ = (
    ()
)
__all__ = (
    []
)
__all__ = (
    (),
)
__all__ = (
    [],
)
__all__ = (
    "foo", [], "bar"
)
__all__ = [
    "foo", (), "bar"
]

__all__ = "foo", "an" "implicitly_concatenated_second_item", not_a_string_literal

```

<!-- fmt:on -->
