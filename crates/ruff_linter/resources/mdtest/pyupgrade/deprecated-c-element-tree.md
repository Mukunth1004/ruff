# `deprecated-c-element-tree` (`UP023`)

```toml
target-version = "py315"

[lint]
select = ["UP023"]
```

## Only the deprecated module listed

When only `cElementTree` is listed, replacing it with `ElementTree` would make the import eager, so
the diagnostic has no fix.

```py
__lazy_modules__ = ["xml.etree.cElementTree"]
import xml.etree.cElementTree as ET  # snapshot: deprecated-c-element-tree
```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
 --> src/mdtest_snippet.py:2:8
  |
2 | import xml.etree.cElementTree as ET  # snapshot: deprecated-c-element-tree
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
```

## Members of the same containing module

Replacing a member imported from `xml.etree` leaves the containing module unchanged. The import
remains eager, so the diagnostic includes a fix.

```py
__lazy_modules__ = ["xml.etree.cElementTree"]
from xml.etree import cElementTree as ET  # snapshot: deprecated-c-element-tree
```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
 --> src/mdtest_snippet.py:2:23
  |
2 | from xml.etree import cElementTree as ET  # snapshot: deprecated-c-element-tree
  |                       ^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
  |
1 | __lazy_modules__ = ["xml.etree.cElementTree"]
  - from xml.etree import cElementTree as ET  # snapshot: deprecated-c-element-tree
2 + from xml.etree import ElementTree as ET  # snapshot: deprecated-c-element-tree
  |
```

## Star imports

Star imports remain eager regardless of `__lazy_modules__`, so replacing their module preserves
laziness and the diagnostic includes a fix.

```py
__lazy_modules__ = ["xml.etree.cElementTree"]
from xml.etree.cElementTree import *  # snapshot: deprecated-c-element-tree
```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
 --> src/mdtest_snippet.py:2:1
  |
2 | from xml.etree.cElementTree import *  # snapshot: deprecated-c-element-tree
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
  |
1 | __lazy_modules__ = ["xml.etree.cElementTree"]
  - from xml.etree.cElementTree import *  # snapshot: deprecated-c-element-tree
2 + from xml.etree.ElementTree import *  # snapshot: deprecated-c-element-tree
  |
```

## Import spellings and bindings

Ruff replaces deprecated `cElementTree` imports with `ElementTree` while preserving import aliases,
spacing, and surrounding members. The unaliased imports of the module or member shown below remain
unchanged, as does the relative import.

<!-- fmt:off -->

```py
# These two imports have something after cElementTree, so they should be fixed.
# snapshot: deprecated-c-element-tree
from xml.etree.cElementTree import XML, Element, SubElement
```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
 --> src/mdtest_snippet.py:3:1
  |
3 | from xml.etree.cElementTree import XML, Element, SubElement
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
  |
2 | # snapshot: deprecated-c-element-tree
  - from xml.etree.cElementTree import XML, Element, SubElement
3 + from xml.etree.ElementTree import XML, Element, SubElement
4 | # snapshot: deprecated-c-element-tree
  |
```

```py
# snapshot: deprecated-c-element-tree
import xml.etree.cElementTree as ET

```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
 --> src/mdtest_snippet.py:5:8
  |
5 | import xml.etree.cElementTree as ET
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
  |
4 | # snapshot: deprecated-c-element-tree
  - import xml.etree.cElementTree as ET
5 + import xml.etree.ElementTree as ET
6 |
  |
```

```py
# Weird spacing should not cause issues.
# snapshot: deprecated-c-element-tree
from   xml.etree.cElementTree    import  XML
```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
 --> src/mdtest_snippet.py:9:1
  |
9 | from   xml.etree.cElementTree    import  XML
  | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
   |
8  | # snapshot: deprecated-c-element-tree
   - from   xml.etree.cElementTree    import  XML
9  + from   xml.etree.ElementTree    import  XML
10 | # snapshot: deprecated-c-element-tree
   |
```

```py
# snapshot: deprecated-c-element-tree
import    xml.etree.cElementTree       as      ET

```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
  --> src/mdtest_snippet.py:11:11
   |
11 | import    xml.etree.cElementTree       as      ET
   |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
   |
10 | # snapshot: deprecated-c-element-tree
   - import    xml.etree.cElementTree       as      ET
11 + import    xml.etree.ElementTree       as      ET
12 |
   |
```

```py
# Multi line imports should also work fine.
# snapshot: deprecated-c-element-tree
from xml.etree.cElementTree import (
    XML,
    Element,
    SubElement,
)
```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
  --> src/mdtest_snippet.py:15:1
   |
15 | / from xml.etree.cElementTree import (
16 | |     XML,
17 | |     Element,
18 | |     SubElement,
19 | | )
   | |_^
help: Replace with `ElementTree`
   |
14 | # snapshot: deprecated-c-element-tree
   - from xml.etree.cElementTree import (
15 + from xml.etree.ElementTree import (
16 |     XML,
   |
```

```py
if True:
    # error: 12 [deprecated-c-element-tree] "`cElementTree` is deprecated, use `ElementTree`"
    import xml.etree.cElementTree as ET
    # snapshot: deprecated-c-element-tree
    from xml.etree import cElementTree as CET

```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
  --> src/mdtest_snippet.py:24:27
   |
24 |     from xml.etree import cElementTree as CET
   |                           ^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
   |
23 |     # snapshot: deprecated-c-element-tree
   -     from xml.etree import cElementTree as CET
24 +     from xml.etree import ElementTree as CET
25 |
   |
```

```py
# error: 23 [deprecated-c-element-tree] "`cElementTree` is deprecated, use `ElementTree`"
from xml.etree import cElementTree as ET

```

```py
# snapshot: deprecated-c-element-tree
import contextlib, xml.etree.cElementTree as ET

```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
  --> src/mdtest_snippet.py:30:20
   |
30 | import contextlib, xml.etree.cElementTree as ET
   |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
   |
29 | # snapshot: deprecated-c-element-tree
   - import contextlib, xml.etree.cElementTree as ET
30 + import contextlib, xml.etree.ElementTree as ET
31 |
   |
```

```py
# This should fix the second, but not the first invocation.
# snapshot: deprecated-c-element-tree
import xml.etree.cElementTree, xml.etree.cElementTree as ET

```

```snapshot
error[UP023]: `cElementTree` is deprecated, use `ElementTree`
  --> src/mdtest_snippet.py:34:32
   |
34 | import xml.etree.cElementTree, xml.etree.cElementTree as ET
   |                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `ElementTree`
   |
33 | # snapshot: deprecated-c-element-tree
   - import xml.etree.cElementTree, xml.etree.cElementTree as ET
34 + import xml.etree.cElementTree, xml.etree.ElementTree as ET
35 |
   |
```

```py
# The below items should NOT be changed.
import xml.etree.cElementTree

from .xml.etree.cElementTree import XML

from xml.etree import cElementTree

```

<!-- fmt:on -->
