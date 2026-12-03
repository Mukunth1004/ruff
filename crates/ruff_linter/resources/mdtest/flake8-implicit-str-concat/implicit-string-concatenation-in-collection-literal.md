# `implicit-string-concatenation-in-collection-literal` (`ISC004`)

```toml
target-version = "py315"
lint.select = ["ISC004"]
```

## Collection elements

Adjacent string literals can accidentally merge two intended collection elements. The unsafe fix
wraps the concatenation in parentheses; adding a missing comma may be the intended correction.

<!-- fmt:off -->

```py
facts = (
    "Lobsters have blue blood.",
    "The liver is the only human organ that can fully regenerate itself.",
    # snapshot: implicit-string-concatenation-in-collection-literal
    "Clarinets are made almost entirely out of wood from the mpingo tree."
    "In 1971, astronaut Alan Shepard played golf on the moon.",
)

```

```snapshot
error[ISC004]: Unparenthesized implicit string concatenation in collection
 --> src/mdtest_snippet.py:5:5
  |
5 | /     "Clarinets are made almost entirely out of wood from the mpingo tree."
6 | |     "In 1971, astronaut Alan Shepard played golf on the moon.",
  | |______________________________________________________________^
help: Did you forget a comma?
help: Wrap implicitly concatenated strings in parentheses
  |
4 |     # snapshot: implicit-string-concatenation-in-collection-literal
  -     "Clarinets are made almost entirely out of wood from the mpingo tree."
  -     "In 1971, astronaut Alan Shepard played golf on the moon.",
5 +     ("Clarinets are made almost entirely out of wood from the mpingo tree."
6 +     "In 1971, astronaut Alan Shepard played golf on the moon."),
7 | )
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
facts = [
    "Lobsters have blue blood.",
    "The liver is the only human organ that can fully regenerate itself.",
    # snapshot: implicit-string-concatenation-in-collection-literal
    "Clarinets are made almost entirely out of wood from the mpingo tree."
    "In 1971, astronaut Alan Shepard played golf on the moon.",
]

```

```snapshot
error[ISC004]: Unparenthesized implicit string concatenation in collection
  --> src/mdtest_snippet.py:13:5
   |
13 | /     "Clarinets are made almost entirely out of wood from the mpingo tree."
14 | |     "In 1971, astronaut Alan Shepard played golf on the moon.",
   | |______________________________________________________________^
help: Did you forget a comma?
help: Wrap implicitly concatenated strings in parentheses
   |
12 |     # snapshot: implicit-string-concatenation-in-collection-literal
   -     "Clarinets are made almost entirely out of wood from the mpingo tree."
   -     "In 1971, astronaut Alan Shepard played golf on the moon.",
13 +     ("Clarinets are made almost entirely out of wood from the mpingo tree."
14 +     "In 1971, astronaut Alan Shepard played golf on the moon."),
15 | ]
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
facts = {
    "Lobsters have blue blood.",
    "The liver is the only human organ that can fully regenerate itself.",
    # snapshot: implicit-string-concatenation-in-collection-literal
    "Clarinets are made almost entirely out of wood from the mpingo tree."
    "In 1971, astronaut Alan Shepard played golf on the moon.",
}

```

```snapshot
error[ISC004]: Unparenthesized implicit string concatenation in collection
  --> src/mdtest_snippet.py:21:5
   |
21 | /     "Clarinets are made almost entirely out of wood from the mpingo tree."
22 | |     "In 1971, astronaut Alan Shepard played golf on the moon.",
   | |______________________________________________________________^
help: Did you forget a comma?
help: Wrap implicitly concatenated strings in parentheses
   |
20 |     # snapshot: implicit-string-concatenation-in-collection-literal
   -     "Clarinets are made almost entirely out of wood from the mpingo tree."
   -     "In 1971, astronaut Alan Shepard played golf on the moon.",
21 +     ("Clarinets are made almost entirely out of wood from the mpingo tree."
22 +     "In 1971, astronaut Alan Shepard played golf on the moon."),
23 | }
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Comments between literals

A comment between adjacent literals does not prevent implicit concatenation. The fix preserves the
comment while parenthesizing the combined expression.

<!-- fmt:off -->

```py
facts = (
    # snapshot: implicit-string-concatenation-in-collection-literal
    "Octopuses have three hearts."
    # Missing comma here.
    "Honey never spoils.",
)

```

```snapshot
error[ISC004]: Unparenthesized implicit string concatenation in collection
 --> src/mdtest_snippet.py:3:5
  |
3 | /     "Octopuses have three hearts."
4 | |     # Missing comma here.
5 | |     "Honey never spoils.",
  | |_________________________^
help: Did you forget a comma?
help: Wrap implicitly concatenated strings in parentheses
  |
2 |     # snapshot: implicit-string-concatenation-in-collection-literal
  -     "Octopuses have three hearts."
3 +     ("Octopuses have three hearts."
4 |     # Missing comma here.
  -     "Honey never spoils.",
5 +     "Honey never spoils."),
6 | )
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
facts = [
    # snapshot: implicit-string-concatenation-in-collection-literal
    "Octopuses have three hearts."
    # Missing comma here.
    "Honey never spoils.",
]

```

```snapshot
error[ISC004]: Unparenthesized implicit string concatenation in collection
  --> src/mdtest_snippet.py:10:5
   |
10 | /     "Octopuses have three hearts."
11 | |     # Missing comma here.
12 | |     "Honey never spoils.",
   | |_________________________^
help: Did you forget a comma?
help: Wrap implicitly concatenated strings in parentheses
   |
9  |     # snapshot: implicit-string-concatenation-in-collection-literal
   -     "Octopuses have three hearts."
10 +     ("Octopuses have three hearts."
11 |     # Missing comma here.
   -     "Honey never spoils.",
12 +     "Honey never spoils."),
13 | ]
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
facts = {
    # snapshot: implicit-string-concatenation-in-collection-literal
    "Octopuses have three hearts."
    # Missing comma here.
    "Honey never spoils.",
}

```

```snapshot
error[ISC004]: Unparenthesized implicit string concatenation in collection
  --> src/mdtest_snippet.py:17:5
   |
17 | /     "Octopuses have three hearts."
18 | |     # Missing comma here.
19 | |     "Honey never spoils.",
   | |_________________________^
help: Did you forget a comma?
help: Wrap implicitly concatenated strings in parentheses
   |
16 |     # snapshot: implicit-string-concatenation-in-collection-literal
   -     "Octopuses have three hearts."
17 +     ("Octopuses have three hearts."
18 |     # Missing comma here.
   -     "Honey never spoils.",
19 +     "Honey never spoils."),
20 | }
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Intentional concatenation

A parenthesized concatenation inside a collection is accepted. Parentheses around a single string
expression also do not make it a collection.

<!-- fmt:off -->

```py
facts = {
    (
        "Clarinets are made almost entirely out of wood from the mpingo tree."
        "In 1971, astronaut Alan Shepard played golf on the moon."
    ),
}

```

<!-- fmt:on -->

<!-- fmt:off -->

```py
facts = (
    (
        "Clarinets are made almost entirely out of wood from the mpingo tree."
        "In 1971, astronaut Alan Shepard played golf on the moon."
    ),
)

```

<!-- fmt:on -->

<!-- fmt:off -->

```py
facts = [
    (
        "Clarinets are made almost entirely out of wood from the mpingo tree."
        "In 1971, astronaut Alan Shepard played golf on the moon."
    ),
]

```

<!-- fmt:on -->

<!-- fmt:off -->

```py
facts = (
    "Lobsters have blue blood.\n"
    "The liver is the only human organ that can fully regenerate itself.\n"
    "Clarinets are made almost entirely out of wood from the mpingo tree.\n"
    "In 1971, astronaut Alan Shepard played golf on the moon.\n"
)

```

<!-- fmt:on -->
