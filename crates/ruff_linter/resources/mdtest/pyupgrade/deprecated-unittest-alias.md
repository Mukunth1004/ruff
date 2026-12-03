# `deprecated-unittest-alias` (`UP005`)

```toml
target-version = "py315"
lint.select = ["UP005"]
```

## Deprecated assertion aliases

Deprecated `unittest.TestCase` method aliases are replaced with their supported names. The replacement preserves spacing before the call, and a supported method name is left alone.

<!-- fmt:off -->

```py
import unittest


class Suite(unittest.TestCase):
    def test(self) -> None:
        # snapshot: deprecated-unittest-alias
        self.assertEquals (1, 2)
```

```snapshot
error[UP005]: `assertEquals` is deprecated, use `assertEqual`
 --> src/mdtest_snippet.py:7:9
  |
7 |         self.assertEquals (1, 2)
  |         ^^^^^^^^^^^^^^^^^
help: Replace `assertEqual` with `assertEquals`
  |
6 |         # snapshot: deprecated-unittest-alias
  -         self.assertEquals (1, 2)
7 +         self.assertEqual (1, 2)
8 |         # snapshot: deprecated-unittest-alias
  |
```

```py
        # snapshot: deprecated-unittest-alias
        self.assertEquals(1, 2)
```

```snapshot
error[UP005]: `assertEquals` is deprecated, use `assertEqual`
 --> src/mdtest_snippet.py:9:9
  |
9 |         self.assertEquals(1, 2)
  |         ^^^^^^^^^^^^^^^^^
help: Replace `assertEqual` with `assertEquals`
   |
8  |         # snapshot: deprecated-unittest-alias
   -         self.assertEquals(1, 2)
9  +         self.assertEqual(1, 2)
10 |         self.assertEqual(3, 4)
   |
```

```py
        self.assertEqual(3, 4)
        # snapshot: deprecated-unittest-alias
        self.failUnlessAlmostEqual(1, 1.1)
```

```snapshot
error[UP005]: `failUnlessAlmostEqual` is deprecated, use `assertAlmostEqual`
  --> src/mdtest_snippet.py:12:9
   |
12 |         self.failUnlessAlmostEqual(1, 1.1)
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `assertAlmostEqual` with `failUnlessAlmostEqual`
   |
11 |         # snapshot: deprecated-unittest-alias
   -         self.failUnlessAlmostEqual(1, 1.1)
12 +         self.assertAlmostEqual(1, 1.1)
13 |         # snapshot: deprecated-unittest-alias
   |
```

```py
        # snapshot: deprecated-unittest-alias
        self.assertNotRegexpMatches("a", "b")

```

```snapshot
error[UP005]: `assertNotRegexpMatches` is deprecated, use `assertNotRegex`
  --> src/mdtest_snippet.py:14:9
   |
14 |         self.assertNotRegexpMatches("a", "b")
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace `assertNotRegex` with `assertNotRegexpMatches`
   |
13 |         # snapshot: deprecated-unittest-alias
   -         self.assertNotRegexpMatches("a", "b")
14 +         self.assertNotRegex("a", "b")
   |
```

<!-- fmt:on -->
