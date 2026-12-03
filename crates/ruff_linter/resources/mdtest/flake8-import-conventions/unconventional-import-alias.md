# `unconventional-import-alias` (`ICN001`)

```toml
target-version = "py315"
lint.select = ["ICN001"]
```

## Extending the default aliases

```toml
target-version = "py315"
lint.select = ["ICN001"]
[lint.flake8-import-conventions.extend-aliases]
"dask.array" = "da"
"dask.dataframe" = "dd"
```

`extend-aliases` adds the Dask aliases while retaining the default conventions. An import without its
conventional alias is reported; unaliased submodule imports cannot be renamed automatically.

<!-- fmt:off -->

```py
import math  # not checked

# snapshot: unconventional-import-alias
import altair  # unconventional
# snapshot: unconventional-import-alias
import dask.array  # unconventional
# error: [unconventional-import-alias] "`dask.dataframe` should be imported as `dd`"
import dask.dataframe  # unconventional
# error: [unconventional-import-alias] "`matplotlib.pyplot` should be imported as `plt`"
import matplotlib.pyplot  # unconventional
# error: [unconventional-import-alias] "`numpy` should be imported as `np`"
import numpy  # unconventional
# error: [unconventional-import-alias] "`pandas` should be imported as `pd`"
import pandas  # unconventional
# error: [unconventional-import-alias] "`seaborn` should be imported as `sns`"
import seaborn  # unconventional
# error: [unconventional-import-alias] "`tensorflow` should be imported as `tf`"
import tensorflow  # unconventional
# error: [unconventional-import-alias] "`holoviews` should be imported as `hv`"
import holoviews  # unconventional
# error: [unconventional-import-alias] "`panel` should be imported as `pn`"
import panel  # unconventional
# error: [unconventional-import-alias] "`plotly.express` should be imported as `px`"
import plotly.express  # unconventional
# error: [unconventional-import-alias] "`matplotlib` should be imported as `mpl`"
import matplotlib  # unconventional
# error: [unconventional-import-alias] "`polars` should be imported as `pl`"
import polars  # unconventional
# error: [unconventional-import-alias] "`pyarrow` should be imported as `pa`"
import pyarrow  # unconventional

```

```snapshot
error[ICN001]: `altair` should be imported as `alt`
 --> src/mdtest_snippet.py:4:8
  |
4 | import altair  # unconventional
  |        ^^^^^^
help: Alias `altair` to `alt`


error[ICN001]: `dask.array` should be imported as `da`
 --> src/mdtest_snippet.py:6:8
  |
6 | import dask.array  # unconventional
  |        ^^^^^^^^^^
help: Alias `dask.array` to `da`
```

<!-- fmt:on -->

An incorrect explicit alias is reported too. Later imports with the desired aliases shadow those
names in this scope, so the earlier imports have no fix.

<!-- fmt:off -->

```py

# snapshot: unconventional-import-alias
import altair as altr  # unconventional
# error: [unconventional-import-alias] "`matplotlib.pyplot` should be imported as `plt`"
import matplotlib.pyplot as plot  # unconventional
# snapshot: unconventional-import-alias
import dask.array as darray  # unconventional
# error: [unconventional-import-alias] "`dask.dataframe` should be imported as `dd`"
import dask.dataframe as ddf  # unconventional
# error: [unconventional-import-alias] "`numpy` should be imported as `np`"
import numpy as nmp  # unconventional
# error: [unconventional-import-alias] "`pandas` should be imported as `pd`"
import pandas as pdas  # unconventional
# error: [unconventional-import-alias] "`seaborn` should be imported as `sns`"
import seaborn as sbrn  # unconventional
# error: [unconventional-import-alias] "`tensorflow` should be imported as `tf`"
import tensorflow as tfz  # unconventional
# error: [unconventional-import-alias] "`holoviews` should be imported as `hv`"
import holoviews as hsv  # unconventional
# error: [unconventional-import-alias] "`panel` should be imported as `pn`"
import panel as pns  # unconventional
# error: [unconventional-import-alias] "`plotly.express` should be imported as `px`"
import plotly.express as pltx  # unconventional
# error: [unconventional-import-alias] "`matplotlib` should be imported as `mpl`"
import matplotlib as ml  # unconventional
# error: [unconventional-import-alias] "`polars` should be imported as `pl`"
import polars as ps # unconventional
# error: [unconventional-import-alias] "`pyarrow` should be imported as `pa`"
import pyarrow as arr  # unconventional

```

```snapshot
error[ICN001]: `altair` should be imported as `alt`
  --> src/mdtest_snippet.py:34:18
   |
34 | import altair as altr  # unconventional
   |                  ^^^^
help: Alias `altair` to `alt`


error[ICN001]: `dask.array` should be imported as `da`
  --> src/mdtest_snippet.py:38:22
   |
38 | import dask.array as darray  # unconventional
   |                      ^^^^^^
help: Alias `dask.array` to `da`
```

<!-- fmt:on -->

The configured aliases are accepted, as are imports not covered by a convention.

<!-- fmt:off -->

```py

import altair as alt  # conventional
import dask.array as da  # conventional
import dask.dataframe as dd  # conventional
import matplotlib.pyplot as plt  # conventional
import numpy as np  # conventional
import pandas as pd  # conventional
import seaborn as sns  # conventional
import tensorflow as tf # conventional
import holoviews as hv  # conventional
import panel as pn  # conventional
import plotly.express as px  # conventional
import matplotlib as mpl  # conventional
import polars as pl # conventional
import pyarrow as pa  # conventional

from tensorflow.keras import Model  # conventional

```

<!-- fmt:on -->

The `numpy.typing` submodule has its own `npt` convention.

<!-- fmt:off -->

```py

# snapshot: unconventional-import-alias
import numpy.typing  # unconventional
# snapshot: unconventional-import-alias
import numpy.typing as nt  # unconventional
import numpy.typing as npt  # conventional
```

```snapshot
error[ICN001]: `numpy.typing` should be imported as `npt`
  --> src/mdtest_snippet.py:82:8
   |
82 | import numpy.typing  # unconventional
   |        ^^^^^^^^^^^^
help: Alias `numpy.typing` to `npt`


error[ICN001]: `numpy.typing` should be imported as `npt`
  --> src/mdtest_snippet.py:84:24
   |
84 | import numpy.typing as nt  # unconventional
   |                        ^^
help: Alias `numpy.typing` to `npt`
```

<!-- fmt:on -->

## Replacing the default aliases

```toml
target-version = "py315"
lint.select = ["ICN001"]
[lint.flake8-import-conventions.aliases]
altair = "alt"
"matplotlib.pyplot" = "plt"
pandas = "pd"
seaborn = "sns"
```

Replacing `aliases` removes the other defaults. In particular, NumPy imports are no longer checked,
while the listed modules still require their configured aliases.

<!-- fmt:off -->

```py
import math  # not checked

# snapshot: unconventional-import-alias
import altair  # unconventional
# error: [unconventional-import-alias] "`matplotlib.pyplot` should be imported as `plt`"
import matplotlib.pyplot  # unconventional
import numpy  # not checked
# error: [unconventional-import-alias] "`pandas` should be imported as `pd`"
import pandas  # unconventional
# error: [unconventional-import-alias] "`seaborn` should be imported as `sns`"
import seaborn  # unconventional

```

```snapshot
error[ICN001]: `altair` should be imported as `alt`
 --> src/mdtest_snippet.py:4:8
  |
4 | import altair  # unconventional
  |        ^^^^^^
help: Alias `altair` to `alt`
```

<!-- fmt:on -->

<!-- fmt:off -->

```py

# snapshot: unconventional-import-alias
import altair as altr  # unconventional
# error: [unconventional-import-alias] "`matplotlib.pyplot` should be imported as `plt`"
import matplotlib.pyplot as plot  # unconventional
import numpy as nmp  # not checked
# error: [unconventional-import-alias] "`pandas` should be imported as `pd`"
import pandas as pdas  # unconventional
# error: [unconventional-import-alias] "`seaborn` should be imported as `sns`"
import seaborn as sbrn  # unconventional

```

```snapshot
error[ICN001]: `altair` should be imported as `alt`
  --> src/mdtest_snippet.py:15:18
   |
15 | import altair as altr  # unconventional
   |                  ^^^^
help: Alias `altair` to `alt`
```

<!-- fmt:on -->

Imports using the remaining conventional aliases are accepted.

<!-- fmt:off -->

```py

import altair as alt  # conventional
import matplotlib.pyplot as plt  # conventional
import numpy as np  # not checked
import pandas as pd  # conventional
import seaborn as sns  # conventional

```

<!-- fmt:on -->

## Overriding a default alias

```toml
target-version = "py315"
lint.select = ["ICN001"]
[lint.flake8-import-conventions.extend-aliases]
numpy = "nmp"
```

Extending an existing key overrides its default alias. NumPy now requires `nmp` instead of `np`;
other default conventions still apply.

<!-- fmt:off -->

```py
import math  # not checked

# error: [unconventional-import-alias] "`altair` should be imported as `alt`"
import altair  # unconventional
# error: [unconventional-import-alias] "`matplotlib.pyplot` should be imported as `plt`"
import matplotlib.pyplot  # unconventional
# snapshot: unconventional-import-alias
import numpy  # unconventional
# error: [unconventional-import-alias] "`pandas` should be imported as `pd`"
import pandas  # unconventional
# error: [unconventional-import-alias] "`seaborn` should be imported as `sns`"
import seaborn  # unconventional

```

```snapshot
error[ICN001]: `numpy` should be imported as `nmp`
 --> src/mdtest_snippet.py:8:8
  |
8 | import numpy  # unconventional
  |        ^^^^^
help: Alias `numpy` to `nmp`
```

<!-- fmt:on -->

<!-- fmt:off -->

```py

# error: [unconventional-import-alias] "`altair` should be imported as `alt`"
import altair as altr  # unconventional
# error: [unconventional-import-alias] "`matplotlib.pyplot` should be imported as `plt`"
import matplotlib.pyplot as plot  # unconventional
# snapshot: unconventional-import-alias
import numpy as np  # unconventional
# error: [unconventional-import-alias] "`pandas` should be imported as `pd`"
import pandas as pdas  # unconventional
# error: [unconventional-import-alias] "`seaborn` should be imported as `sns`"
import seaborn as sbrn  # unconventional

```

```snapshot
error[ICN001]: `numpy` should be imported as `nmp`
  --> src/mdtest_snippet.py:20:17
   |
20 | import numpy as np  # unconventional
   |                 ^^
help: Alias `numpy` to `nmp`
```

<!-- fmt:on -->

The replacement NumPy alias and the unchanged defaults are accepted.

<!-- fmt:off -->

```py

import altair as alt  # conventional
import matplotlib.pyplot as plt  # conventional
import numpy as nmp  # conventional
import pandas as pd  # conventional
import seaborn as sns  # conventional

```

<!-- fmt:on -->

## From imports and relative imports

```toml
target-version = "py315"
lint.select = ["ICN001"]
[lint.flake8-import-conventions.extend-aliases]
"xml.dom.minidom" = "md"
"xml.dom.minidom.parseString" = "pstr"
```

A convention can apply to a module imported directly or through a `from` import, and can also name an
imported function. The highlighted range follows the particular imported name or alias.

<!-- fmt:off -->

```py
# Test absolute imports
# Violation cases
# snapshot: unconventional-import-alias
import xml.dom.minidom
# snapshot: unconventional-import-alias
import xml.dom.minidom as wrong

```

```snapshot
error[ICN001]: `xml.dom.minidom` should be imported as `md`
 --> src/mdtest_snippet.py:4:8
  |
4 | import xml.dom.minidom
  |        ^^^^^^^^^^^^^^^
help: Alias `xml.dom.minidom` to `md`


error[ICN001]: `xml.dom.minidom` should be imported as `md`
 --> src/mdtest_snippet.py:6:27
  |
6 | import xml.dom.minidom as wrong
  |                           ^^^^^
help: Alias `xml.dom.minidom` to `md`
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
# snapshot: unconventional-import-alias
from xml.dom import minidom as wrong
# snapshot: unconventional-import-alias
from xml.dom import minidom

```

```snapshot
error[ICN001]: `xml.dom.minidom` should be imported as `md`
 --> src/mdtest_snippet.py:9:32
  |
9 | from xml.dom import minidom as wrong
  |                                ^^^^^
help: Alias `xml.dom.minidom` to `md`


error[ICN001]: `xml.dom.minidom` should be imported as `md`
  --> src/mdtest_snippet.py:11:21
   |
11 | from xml.dom import minidom
   |                     ^^^^^^^
help: Alias `xml.dom.minidom` to `md`
```

<!-- fmt:on -->

<!-- fmt:off -->

```py
# snapshot: unconventional-import-alias
from xml.dom.minidom import parseString as wrong  # Ensure ICN001 throws on function import.
# snapshot: unconventional-import-alias
from xml.dom.minidom import parseString
# snapshot: unconventional-import-alias
from xml.dom.minidom import parse, parseString
# snapshot: unconventional-import-alias
from xml.dom.minidom import parse as ps, parseString as wrong

```

```snapshot
error[ICN001]: `xml.dom.minidom.parseString` should be imported as `pstr`
  --> src/mdtest_snippet.py:14:44
   |
14 | from xml.dom.minidom import parseString as wrong  # Ensure ICN001 throws on function import.
   |                                            ^^^^^
help: Alias `xml.dom.minidom.parseString` to `pstr`


error[ICN001]: `xml.dom.minidom.parseString` should be imported as `pstr`
  --> src/mdtest_snippet.py:16:29
   |
16 | from xml.dom.minidom import parseString
   |                             ^^^^^^^^^^^
help: Alias `xml.dom.minidom.parseString` to `pstr`


error[ICN001]: `xml.dom.minidom.parseString` should be imported as `pstr`
  --> src/mdtest_snippet.py:18:36
   |
18 | from xml.dom.minidom import parse, parseString
   |                                    ^^^^^^^^^^^
help: Alias `xml.dom.minidom.parseString` to `pstr`


error[ICN001]: `xml.dom.minidom.parseString` should be imported as `pstr`
  --> src/mdtest_snippet.py:20:57
   |
20 | from xml.dom.minidom import parse as ps, parseString as wrong
   |                                                         ^^^^^
help: Alias `xml.dom.minidom.parseString` to `pstr`
```

<!-- fmt:on -->

Correct aliases are accepted. Absolute conventions do not match relative imports.

<!-- fmt:off -->

```py

# No ICN001 violations
import xml.dom.minidom as md
from xml.dom import minidom as md
from xml.dom.minidom import parseString as pstr
from xml.dom.minidom import parse, parseString as pstr
from xml.dom.minidom import parse as ps, parseString as pstr


# Test relative imports
from ..xml.dom import minidom as okay  # Ensure config "xml.dom.minidom" doesn't catch relative imports

```

<!-- fmt:on -->

## An alias identical to the imported name

```toml
target-version = "py315"
lint.select = ["ICN001"]
[lint.flake8-import-conventions.extend-aliases]
"django.conf.settings" = "settings"
```

When the conventional alias equals the imported name, omitting the alias or repeating it explicitly is
accepted. A different alias receives an unsafe rename fix.

<!-- fmt:off -->

```py
def no_alias():
    from django.conf import settings


def conventional_alias():
    from django.conf import settings as settings

```

<!-- fmt:on -->

<!-- fmt:off -->

```py


def unconventional_alias():
    # snapshot: unconventional-import-alias
    from django.conf import settings as s

```

```snapshot
error[ICN001]: `django.conf.settings` should be imported as `settings`
  --> src/mdtest_snippet.py:12:41
   |
12 |     from django.conf import settings as s
   |                                         ^
help: Alias `django.conf.settings` to `settings`
   |
11 |     # snapshot: unconventional-import-alias
   -     from django.conf import settings as s
12 +     from django.conf import settings as settings
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

## Renaming references and avoiding collisions

A local name in a referencing scope can make the proposed alias unavailable.

<!-- fmt:off -->

```py

# The expected alias is a local variable in the scope of a reference.
# snapshot: unconventional-import-alias
import datetime


def format_time(record):
    dt = datetime.datetime.fromtimestamp(record.created, tz=datetime.UTC)
    return dt.isoformat()

```

```snapshot
error[ICN001]: `datetime` should be imported as `dt`
 --> src/mdtest_snippet.py:4:8
  |
4 | import datetime
  |        ^^^^^^^^
help: Alias `datetime` to `dt`
```

<!-- fmt:on -->

A parameter or an enclosing local binding can also collide with the proposed alias.

<!-- fmt:off -->

```py


def parameter_collision():
    # snapshot: unconventional-import-alias
    import pandas

    def frame(pd):
        return pandas.DataFrame(pd)

    return frame

```

```snapshot
error[ICN001]: `pandas` should be imported as `pd`
  --> src/mdtest_snippet.py:15:12
   |
15 |     import pandas
   |            ^^^^^^
help: Alias `pandas` to `pd`
```

<!-- fmt:on -->

<!-- fmt:off -->

```py


def enclosing_scope_collision():
    # snapshot: unconventional-import-alias
    import numpy

    def outer():
        np = 1

        def inner():
            return numpy.array([np])

        return inner

    return outer

```

```snapshot
error[ICN001]: `numpy` should be imported as `np`
  --> src/mdtest_snippet.py:26:12
   |
26 |     import numpy
   |            ^^^^^
help: Alias `numpy` to `np`
```

<!-- fmt:on -->

When no collision exists, nested references are renamed along with the import.

<!-- fmt:off -->

```py


def alias_available():
    # snapshot: unconventional-import-alias
    import pandas

    def frame(data):
        return pandas.DataFrame(data)

    return frame

```

```snapshot
error[ICN001]: `pandas` should be imported as `pd`
  --> src/mdtest_snippet.py:42:12
   |
42 |     import pandas
   |            ^^^^^^
help: Alias `pandas` to `pd`
   |
41 |     # snapshot: unconventional-import-alias
   -     import pandas
42 +     import pandas as pd
43 |
44 |     def frame(data):
   -         return pandas.DataFrame(data)
45 +         return pd.DataFrame(data)
46 |
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
