# `docstring-starts-with-lowercase-letter` (`D403`)

```toml
target-version = "py315"
lint.select = ["D403"]
lint.pydocstyle.ignore-decorators = ["functools.wraps"]
lint.pydocstyle.property-decorators = ["gi.repository.GObject.Property"]
```

## Capitalizing the first word

<!-- fmt:off -->

Ruff offers a safe fix to capitalize the first word of a summary.

```py
def bad_function():
    # snapshot: docstring-starts-with-lowercase-letter
    """this docstring is not capitalized"""

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `this` -> `This`
 --> src/mdtest_snippet.py:3:5
  |
3 |     """this docstring is not capitalized"""
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Capitalize `this` to `This`
  |
2 |     # snapshot: docstring-starts-with-lowercase-letter
  -     """this docstring is not capitalized"""
3 +     """This docstring is not capitalized"""
4 |
  |
```

Already-capitalized summaries remain accepted, including when they start on the next line or are preceded by a space.

```py
def good_function():
    """This docstring is capitalized."""

def other_function():
    """
    This docstring is capitalized."""

def another_function():
    """ This docstring is capitalized."""

```

These non-ASCII or non-alphabetic first words are not changed.

```py
def utf8_function():
    """éste docstring is capitalized."""

def uppercase_char_not_possible():
    """'args' is not capitalized."""

def non_alphabetic():
    """th!is is not capitalized."""

def non_ascii():
    """th•s is not capitalized."""

def all_caps():
    """th•s is not capitalized."""

```

A single lowercase word can be capitalized with or without terminal punctuation.

```py
def single_word():
    # snapshot: docstring-starts-with-lowercase-letter
    """singleword."""

def single_word_no_dot():
    # snapshot: docstring-starts-with-lowercase-letter
    """singleword"""

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:32:5
   |
32 |     """singleword."""
   |     ^^^^^^^^^^^^^^^^^
help: Capitalize `singleword` to `Singleword`
   |
31 |     # snapshot: docstring-starts-with-lowercase-letter
   -     """singleword."""
32 +     """Singleword."""
33 |
   |


error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:36:5
   |
36 |     """singleword"""
   |     ^^^^^^^^^^^^^^^^
help: Capitalize `singleword` to `Singleword`
   |
35 |     # snapshot: docstring-starts-with-lowercase-letter
   -     """singleword"""
36 +     """Singleword"""
37 |
   |
```

The first word can occur on the opening line of a multiline docstring.

```py
def single_word_newline():
    # snapshot: docstring-starts-with-lowercase-letter
    """singleword

    """

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:40:5
   |
40 | /     """singleword
41 | |
42 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
39 |     # snapshot: docstring-starts-with-lowercase-letter
   -     """singleword
40 +     """Singleword
41 |
   |
```

Terminal punctuation does not prevent the same capitalization.

```py
def single_word_dot_newline():
    # snapshot: docstring-starts-with-lowercase-letter
    """singleword.

    """

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:46:5
   |
46 | /     """singleword.
47 | |
48 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
45 |     # snapshot: docstring-starts-with-lowercase-letter
   -     """singleword.
46 +     """Singleword.
47 |
   |
```

The first word may instead start on the line after the opening quotes.

```py
def single_word_second_line():
    # snapshot: docstring-starts-with-lowercase-letter
    """
    singleword
    """

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:52:5
   |
52 | /     """
53 | |     singleword
54 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
52 |     """
   -     singleword
53 +     Singleword
54 |     """
   |
```

That form can also include a period.

```py
def single_word_dot_second_line():
    # snapshot: docstring-starts-with-lowercase-letter
    """
    singleword.
    """

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:58:5
   |
58 | /     """
59 | |     singleword.
60 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
58 |     """
   -     singleword.
59 +     Singleword.
60 |     """
   |
```

Further paragraphs remain unchanged when the first word is capitalized.

```py
def single_word_then_more_text():
    # snapshot: docstring-starts-with-lowercase-letter
    """singleword

    This is more text.
    """

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:64:5
   |
64 | /     """singleword
65 | |
66 | |     This is more text.
67 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
63 |     # snapshot: docstring-starts-with-lowercase-letter
   -     """singleword
64 +     """Singleword
65 |
   |
```

A period before those paragraphs is preserved.

```py
def single_word_dot_then_more_text():
    # snapshot: docstring-starts-with-lowercase-letter
    """singleword.

    This is more text.
    """

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:71:5
   |
71 | /     """singleword.
72 | |
73 | |     This is more text.
74 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
70 |     # snapshot: docstring-starts-with-lowercase-letter
   -     """singleword.
71 +     """Singleword.
72 |
   |
```

The fix also preserves following paragraphs when the summary starts on the second line.

```py
def single_word_second_line_then_more_text():
    # snapshot: docstring-starts-with-lowercase-letter
    """
    singleword

    This is more text.
    """

```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:78:5
   |
78 | /     """
79 | |     singleword
80 | |
81 | |     This is more text.
82 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
78 |     """
   -     singleword
79 +     Singleword
80 |
   |
```

A period and following paragraph are preserved in the same layout, including at the end of the file.

```py
def single_word_dot_second_line_then_more_text():
    # snapshot: docstring-starts-with-lowercase-letter
    """
    singleword.

    This is more text.
    """
```

```snapshot
error[D403]: First word of the docstring should be capitalized: `singleword` -> `Singleword`
  --> src/mdtest_snippet.py:86:5
   |
86 | /     """
87 | |     singleword.
88 | |
89 | |     This is more text.
90 | |     """
   | |_______^
help: Capitalize `singleword` to `Singleword`
   |
86 |     """
   -     singleword.
87 +     Singleword.
88 |
   |
```

<!-- fmt:on -->
