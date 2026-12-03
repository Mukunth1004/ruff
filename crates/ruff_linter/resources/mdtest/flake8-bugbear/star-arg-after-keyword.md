# `star-arg-after-keyword` (`B026`)

```toml
target-version = "py315"
lint.select = ["B026"]
```

## Positional unpacking after keywords

An unpacked positional argument after a keyword argument is discouraged. Calls using only ordinary
positional and keyword arguments are unaffected.

<!-- fmt:off -->

```py
def foo(bar, baz, bam):
    print(bar, baz, bam)


bar_baz = ["bar", "baz"]

foo("bar", "baz", bam="bam")
foo("bar", baz="baz", bam="bam")
foo(bar="bar", baz="baz", bam="bam")

```

<!-- fmt:on -->

A list literal or a named iterable unpacked after the keyword is reported.

<!-- fmt:off -->

```py
# snapshot: star-arg-after-keyword
foo(bam="bam", *["bar", "baz"])
# snapshot: star-arg-after-keyword
foo(bam="bam", *bar_baz)

```

```snapshot
error[B026]: Star-arg unpacking after a keyword argument is strongly discouraged
  --> src/mdtest_snippet.py:12:16
   |
12 | foo(bam="bam", *["bar", "baz"])
   |                ^^^^^^^^^^^^^^^


error[B026]: Star-arg unpacking after a keyword argument is strongly discouraged
  --> src/mdtest_snippet.py:14:16
   |
14 | foo(bam="bam", *bar_baz)
   |                ^^^^^^^^
```

<!-- fmt:on -->

The check also applies after several keywords and when the unpacked list is empty.

<!-- fmt:off -->

```py
# snapshot: star-arg-after-keyword
foo(baz="baz", bam="bam", *["bar"])
# snapshot: star-arg-after-keyword
foo(bar="bar", baz="baz", bam="bam", *[])

```

```snapshot
error[B026]: Star-arg unpacking after a keyword argument is strongly discouraged
  --> src/mdtest_snippet.py:17:27
   |
17 | foo(baz="baz", bam="bam", *["bar"])
   |                           ^^^^^^^^


error[B026]: Star-arg unpacking after a keyword argument is strongly discouraged
  --> src/mdtest_snippet.py:19:38
   |
19 | foo(bar="bar", baz="baz", bam="bam", *[])
   |                                      ^^^
```

<!-- fmt:on -->

Each positional unpacking after a keyword is reported separately. Unpacking before the keyword is
not reported.

<!-- fmt:off -->

```py
# snapshot: star-arg-after-keyword
# snapshot: star-arg-after-keyword
foo(bam="bam", *["bar"], *["baz"])
# snapshot: star-arg-after-keyword
foo(*["bar"], bam="bam", *["baz"])

```

```snapshot
error[B026]: Star-arg unpacking after a keyword argument is strongly discouraged
  --> src/mdtest_snippet.py:23:16
   |
23 | foo(bam="bam", *["bar"], *["baz"])
   |                ^^^^^^^^


error[B026]: Star-arg unpacking after a keyword argument is strongly discouraged
  --> src/mdtest_snippet.py:23:26
   |
23 | foo(bam="bam", *["bar"], *["baz"])
   |                          ^^^^^^^^


error[B026]: Star-arg unpacking after a keyword argument is strongly discouraged
  --> src/mdtest_snippet.py:25:26
   |
25 | foo(*["bar"], bam="bam", *["baz"])
   |                          ^^^^^^^^
```

<!-- fmt:on -->
