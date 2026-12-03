# `non-imperative-docstring-summary` (`D401`)

```toml
target-version = "py315"
lint.select = ["D401"]
lint.pydocstyle.ignore-decorators = ["functools.wraps"]
lint.pydocstyle.property-decorators = ["gi.repository.GObject.Property"]
```

## Imperative summaries

<!-- fmt:off -->

Module docstrings are exempt from this check. These imports provide the property decorators used later.

```py
"""This module docstring does not need to be written in imperative mood."""

from functools import cached_property

from gi.repository import GObject

# Bad examples

```

A function summary written in descriptive rather than imperative form is reported.

```py
def bad_liouiwnlkjl():
    # snapshot: non-imperative-docstring-summary
    """Returns foo."""


```

```snapshot
error[D401]: First line of docstring should be in imperative mood: "Returns foo."
  --> src/mdtest_snippet.py:11:5
   |
11 |     """Returns foo."""
   |     ^^^^^^^^^^^^^^^^^^
```

A summary beginning with `Constructor` is also reported.

```py
def bad_sdgfsdg23245():
    # error: 5 [non-imperative-docstring-summary] "First line of docstring should be in imperative mood: "Constructor for a foo.""
    """Constructor for a foo."""


```

Leading blank lines in a multiline docstring do not hide the first nonempty line.

```py
def bad_sdgfsdg23245777():
    # snapshot: non-imperative-docstring-summary
    """

    Constructor for a boa.

    """


```

```snapshot
error[D401]: First line of docstring should be in imperative mood: "Constructor for a boa."
  --> src/mdtest_snippet.py:21:5
   |
21 | /     """
22 | |
23 | |     Constructor for a boa.
24 | |
25 | |     """
   | |_______^
```

Nested functions are checked as well as their enclosing functions.

```py
def bad_run_something():
    # error: 5 [non-imperative-docstring-summary] "First line of docstring should be in imperative mood: "Runs something""
    """Runs something"""

    def bad_nested():
        # snapshot: non-imperative-docstring-summary
        """Runs other things, nested"""

    bad_nested()


```

```snapshot
error[D401]: First line of docstring should be in imperative mood: "Runs other things, nested"
  --> src/mdtest_snippet.py:34:9
   |
34 |         """Runs other things, nested"""
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

The summary may continue onto another physical line.

```py
def multi_line():
    # snapshot: non-imperative-docstring-summary
    """Writes a logical line that
    extends to two physical lines.
    """


```

```snapshot
error[D401]: First line of docstring should be in imperative mood: "Writes a logical line that"
  --> src/mdtest_snippet.py:41:5
   |
41 | /     """Writes a logical line that
42 | |     extends to two physical lines.
43 | |     """
   | |_______^
```

Imperative summaries and attribute docstrings are accepted.

```py
# Good examples

def good_run_something():
    """Run away."""

    def good_nested():
        """Run to the hills."""

    good_nested()


def good_construct():
    """Construct a beautiful house."""


def good_multi_line():
    """Write a logical line that
    extends to two physical lines.
    """


good_top_level_var = False
"""This top level assignment attribute docstring does not need to be written in imperative mood."""


```

Class and class-attribute docstrings are not required to use imperative mood.

```py
# Classes and their members

class Thingy:
    """This class docstring does not need to be written in imperative mood."""

    _beep = "boop"
    """This class attribute docstring does not need to be written in imperative mood."""

```

Ordinary methods are checked, while property getters are exempt.

```py
    def bad_method(self):
        # snapshot: non-imperative-docstring-summary
        """This method docstring should be written in imperative mood."""

    @property
    def good_property(self):
        """This property method docstring does not need to be written in imperative mood."""
        return self._beep

```

```snapshot
error[D401]: First line of docstring should be in imperative mood: "This method docstring should be written in imperative mood."
  --> src/mdtest_snippet.py:81:9
   |
81 |         """This method docstring should be written in imperative mood."""
   |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

The configured custom property decorator and `cached_property` are also exempt, as are nested class docstrings.

```py
    @GObject.Property
    def good_custom_property(self):
        """This property method docstring does not need to be written in imperative mood."""
        return self._beep

    @cached_property
    def good_cached_property(self):
        """This property method docstring does not need to be written in imperative mood."""
        return 42 * 42

    class NestedThingy:
        """This nested class docstring does not need to be written in imperative mood."""


```

Test functions are exempt from the imperative-mood check.

```py
# Test functions

def test_something():
    """This test function does not need to be written in imperative mood.

    pydocstyle's rationale:
    We exclude tests from the imperative mood check, because to phrase
    their docstring in the imperative mood, they would have to start with
    a highly redundant "Test that ..."
    """


def runTest():
    """This test function does not need to be written in imperative mood, either."""

```

<!-- fmt:on -->
