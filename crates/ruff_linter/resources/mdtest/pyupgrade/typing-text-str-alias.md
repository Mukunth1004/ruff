# `typing-text-str-alias` (`UP019`)

```toml
target-version = "py315"
lint.select = ["UP019"]
```

## Deprecated text annotations

<!-- fmt:off -->

`typing.Text` is deprecated in favor of the builtin `str`. The fix replaces imported and qualified
references with `str`.

```py
import typing
import typing as Hello
from typing import Text
from typing import Text as Goodbye


# snapshot: typing-text-str-alias
def print_word(word: Text) -> None:
    print(word)


```

```snapshot
error[UP019]: `typing.Text` is deprecated, use `str`
 --> src/mdtest_snippet.py:8:22
  |
8 | def print_word(word: Text) -> None:
  |                      ^^^^
help: Replace with `str`
  |
7 | # snapshot: typing-text-str-alias
  - def print_word(word: Text) -> None:
8 + def print_word(word: str) -> None:
9 |     print(word)
  |
```

```py
# snapshot: typing-text-str-alias
def print_second_word(word: typing.Text) -> None:
    print(word)


```

```snapshot
error[UP019]: `typing.Text` is deprecated, use `str`
  --> src/mdtest_snippet.py:13:29
   |
13 | def print_second_word(word: typing.Text) -> None:
   |                             ^^^^^^^^^^^
help: Replace with `str`
   |
12 | # snapshot: typing-text-str-alias
   - def print_second_word(word: typing.Text) -> None:
13 + def print_second_word(word: str) -> None:
14 |     print(word)
   |
```

```py
# snapshot: typing-text-str-alias
def print_third_word(word: Hello.Text) -> None:
    print(word)


```

```snapshot
error[UP019]: `typing.Text` is deprecated, use `str`
  --> src/mdtest_snippet.py:18:28
   |
18 | def print_third_word(word: Hello.Text) -> None:
   |                            ^^^^^^^^^^
help: Replace with `str`
   |
17 | # snapshot: typing-text-str-alias
   - def print_third_word(word: Hello.Text) -> None:
18 + def print_third_word(word: str) -> None:
19 |     print(word)
   |
```

```py
# snapshot: typing-text-str-alias
def print_fourth_word(word: Goodbye) -> None:
    print(word)


```

```snapshot
error[UP019]: `typing.Text` is deprecated, use `str`
  --> src/mdtest_snippet.py:23:29
   |
23 | def print_fourth_word(word: Goodbye) -> None:
   |                             ^^^^^^^
help: Replace with `str`
   |
22 | # snapshot: typing-text-str-alias
   - def print_fourth_word(word: Goodbye) -> None:
23 + def print_fourth_word(word: str) -> None:
24 |     print(word)
   |
```

`typing_extensions.Text` has the same replacement, including module and imported aliases.

```py
import typing_extensions
import typing_extensions as TypingExt
from typing_extensions import Text as TextAlias


# snapshot: typing-text-str-alias
def print_fifth_word(word: typing_extensions.Text) -> None:
    print(word)


```

```snapshot
error[UP019]: `typing_extensions.Text` is deprecated, use `str`
  --> src/mdtest_snippet.py:33:28
   |
33 | def print_fifth_word(word: typing_extensions.Text) -> None:
   |                            ^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `str`
   |
32 | # snapshot: typing-text-str-alias
   - def print_fifth_word(word: typing_extensions.Text) -> None:
33 + def print_fifth_word(word: str) -> None:
34 |     print(word)
   |
```

```py
# snapshot: typing-text-str-alias
def print_sixth_word(word: TypingExt.Text) -> None:
    print(word)


```

```snapshot
error[UP019]: `typing_extensions.Text` is deprecated, use `str`
  --> src/mdtest_snippet.py:38:28
   |
38 | def print_sixth_word(word: TypingExt.Text) -> None:
   |                            ^^^^^^^^^^^^^^
help: Replace with `str`
   |
37 | # snapshot: typing-text-str-alias
   - def print_sixth_word(word: TypingExt.Text) -> None:
38 + def print_sixth_word(word: str) -> None:
39 |     print(word)
   |
```

```py
# snapshot: typing-text-str-alias
def print_seventh_word(word: TextAlias) -> None:
    print(word)

```

```snapshot
error[UP019]: `typing_extensions.Text` is deprecated, use `str`
  --> src/mdtest_snippet.py:43:30
   |
43 | def print_seventh_word(word: TextAlias) -> None:
   |                              ^^^^^^^^^
help: Replace with `str`
   |
42 | # snapshot: typing-text-str-alias
   - def print_seventh_word(word: TextAlias) -> None:
43 + def print_seventh_word(word: str) -> None:
44 |     print(word)
   |
```

<!-- fmt:on -->
