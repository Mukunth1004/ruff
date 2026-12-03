# `numpy2-deprecation` (`NPY201`)

```toml
target-version = "py315"
lint.select = ["NPY201"]
```

## Removed members and type aliases

NumPy 2.0 removes members from its main namespace. For `add_docstring`, Ruff inserts an import
from `numpy.lib` at module scope even though the deprecated access is inside a function.

<!-- fmt:off -->

```py
def func():
    import numpy as np

    # snapshot: numpy2-deprecation
    np.add_docstring

```

```snapshot
error[NPY201]: `np.add_docstring` will be removed in NumPy 2.0. Use `numpy.lib.add_docstring` instead.
 --> src/mdtest_snippet.py:5:5
  |
5 |     np.add_docstring
  |     ^^^^^^^^^^^^^^^^
help: Replace with `numpy.lib.add_docstring`
  |
1 + from numpy.lib import add_docstring
2 | def func():
3 |     import numpy as np
4 |
5 |     # snapshot: numpy2-deprecation
  -     np.add_docstring
6 +     add_docstring
7 |
  |
```

<!-- fmt:on -->

Another member moved to the same module, while internal APIs and conversions requiring a dtype
need manual migration.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.add_newdoc

    # snapshot: numpy2-deprecation
    np.add_newdoc_ufunc

    # snapshot: numpy2-deprecation
    np.asfarray([1,2,3])

```

```snapshot
error[NPY201]: `np.add_newdoc` will be removed in NumPy 2.0. Use `numpy.lib.add_newdoc` instead.
 --> src/mdtest_snippet.py:8:5
  |
8 |     np.add_newdoc
  |     ^^^^^^^^^^^^^
help: Replace with `numpy.lib.add_newdoc`
   |
1  + from numpy.lib import add_newdoc
2  | def func():
--------------------------------------------------------------------------------
8  |     # snapshot: numpy2-deprecation
   -     np.add_newdoc
9  +     add_newdoc
10 |
   |


error[NPY201]: `np.add_newdoc_ufunc` will be removed in NumPy 2.0. `add_newdoc_ufunc` is an internal function.
  --> src/mdtest_snippet.py:11:5
   |
11 |     np.add_newdoc_ufunc
   |     ^^^^^^^^^^^^^^^^^^^


error[NPY201]: `np.asfarray` will be removed in NumPy 2.0. Use `np.asarray` with a `float` dtype instead.
  --> src/mdtest_snippet.py:14:5
   |
14 |     np.asfarray([1,2,3])
   |     ^^^^^^^^^^^
```

<!-- fmt:on -->

The replacement for `byte_bounds` is available only in NumPy 2.0, so its import fix is unsafe.
`cast` requires a manual rewrite.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.byte_bounds(np.array([1,2,3]))

    # snapshot: numpy2-deprecation
    np.cast

```

```snapshot
error[NPY201]: `np.byte_bounds` will be removed in NumPy 2.0. Use `numpy.lib.array_utils.byte_bounds` on NumPy 2.0, or ignore this warning on earlier versions.
  --> src/mdtest_snippet.py:17:5
   |
17 |     np.byte_bounds(np.array([1,2,3]))
   |     ^^^^^^^^^^^^^^
help: Replace with `numpy.lib.array_utils.byte_bounds` (requires NumPy 2.0 or greater)
   |
1  + from numpy.lib.array_utils import byte_bounds
2  | def func():
--------------------------------------------------------------------------------
17 |     # snapshot: numpy2-deprecation
   -     np.byte_bounds(np.array([1,2,3]))
18 +     byte_bounds(np.array([1,2,3]))
19 |
   |
note: This is an unsafe fix and may change runtime behavior


error[NPY201]: `np.cast` will be removed in NumPy 2.0. Use `np.asarray(arr, dtype=dtype)` instead.
  --> src/mdtest_snippet.py:20:5
   |
20 |     np.cast
   |     ^^^^^^^
```

<!-- fmt:on -->

Deprecated complex dtype aliases are renamed within NumPy. The removed compatibility module
instead reports that Python 2 is no longer supported.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.cfloat(12+34j)

    # snapshot: numpy2-deprecation
    np.clongfloat(12+34j)

    # snapshot: numpy2-deprecation
    np.compat

    # snapshot: numpy2-deprecation
    np.complex_(12+34j)

```

```snapshot
error[NPY201]: `np.cfloat` will be removed in NumPy 2.0. Use `numpy.complex128` instead.
  --> src/mdtest_snippet.py:23:5
   |
23 |     np.cfloat(12+34j)
   |     ^^^^^^^^^
help: Replace with `numpy.complex128`
   |
22 |     # snapshot: numpy2-deprecation
   -     np.cfloat(12+34j)
23 +     np.complex128(12+34j)
24 |
   |


error[NPY201]: `np.clongfloat` will be removed in NumPy 2.0. Use `numpy.clongdouble` instead.
  --> src/mdtest_snippet.py:26:5
   |
26 |     np.clongfloat(12+34j)
   |     ^^^^^^^^^^^^^
help: Replace with `numpy.clongdouble`
   |
25 |     # snapshot: numpy2-deprecation
   -     np.clongfloat(12+34j)
26 +     np.clongdouble(12+34j)
27 |
   |


error[NPY201]: `np.compat` will be removed in NumPy 2.0. Python 2 is no longer supported.
  --> src/mdtest_snippet.py:29:5
   |
29 |     np.compat
   |     ^^^^^^^^^


error[NPY201]: `np.complex_` will be removed in NumPy 2.0. Use `numpy.complex128` instead.
  --> src/mdtest_snippet.py:32:5
   |
32 |     np.complex_(12+34j)
   |     ^^^^^^^^^^^
help: Replace with `numpy.complex128`
   |
31 |     # snapshot: numpy2-deprecation
   -     np.complex_(12+34j)
32 +     np.complex128(12+34j)
33 |
   |
```

<!-- fmt:on -->

`DataSource` moves to a submodule; its fix adds an import despite the same name appearing in a
later compatibility fallback. Deprecation helpers require a manual warning or decorator instead.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.DataSource

    # snapshot: numpy2-deprecation
    np.deprecate

    # snapshot: numpy2-deprecation
    np.deprecate_with_doc

```

```snapshot
error[NPY201]: `np.DataSource` will be removed in NumPy 2.0. Use `numpy.lib.npyio.DataSource` instead.
  --> src/mdtest_snippet.py:35:5
   |
35 |     np.DataSource
   |     ^^^^^^^^^^^^^
help: Replace with `numpy.lib.npyio.DataSource`
   |
1  + from numpy.lib.npyio import DataSource
2  | def func():
--------------------------------------------------------------------------------
35 |     # snapshot: numpy2-deprecation
   -     np.DataSource
36 +     DataSource
37 |
   |


error[NPY201]: `np.deprecate` will be removed in NumPy 2.0. Emit `DeprecationWarning` with `warnings.warn` directly, or use `typing.deprecated`.
  --> src/mdtest_snippet.py:38:5
   |
38 |     np.deprecate
   |     ^^^^^^^^^^^^


error[NPY201]: `np.deprecate_with_doc` will be removed in NumPy 2.0. Emit `DeprecationWarning` with `warnings.warn` directly, or use `typing.deprecated`.
  --> src/mdtest_snippet.py:41:5
   |
41 |     np.deprecate_with_doc
   |     ^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

Display, transpose, and type-promotion APIs receive migration guidance. An API without a
replacement is reported without a fix.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.disp(10)

    # snapshot: numpy2-deprecation
    np.fastCopyAndTranspose

    # snapshot: numpy2-deprecation
    np.find_common_type

    # snapshot: numpy2-deprecation
    np.get_array_wrap

```

```snapshot
error[NPY201]: `np.disp` will be removed in NumPy 2.0. Use a dedicated print function instead.
  --> src/mdtest_snippet.py:44:5
   |
44 |     np.disp(10)
   |     ^^^^^^^


error[NPY201]: `np.fastCopyAndTranspose` will be removed in NumPy 2.0. Use `arr.T.copy()` instead.
  --> src/mdtest_snippet.py:47:5
   |
47 |     np.fastCopyAndTranspose
   |     ^^^^^^^^^^^^^^^^^^^^^^^


error[NPY201]: `np.find_common_type` will be removed in NumPy 2.0. Use `numpy.promote_types` or `numpy.result_type` instead. To achieve semantics for the `scalar_types` argument, use `numpy.result_type` and pass the Python values `0`, `0.0`, or `0j`.
  --> src/mdtest_snippet.py:50:5
   |
50 |     np.find_common_type
   |     ^^^^^^^^^^^^^^^^^^^


error[NPY201]: `np.get_array_wrap` will be removed without replacement in NumPy 2.0
  --> src/mdtest_snippet.py:53:5
   |
53 |     np.get_array_wrap
   |     ^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

The floating dtype and infinity aliases have supported NumPy replacements. The old error-state
getter requires the `errstate` context manager.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.float_

    # snapshot: numpy2-deprecation
    np.geterrobj

    # snapshot: numpy2-deprecation
    np.Inf

    # snapshot: numpy2-deprecation
    np.Infinity

    # snapshot: numpy2-deprecation
    np.infty

```

```snapshot
error[NPY201]: `np.float_` will be removed in NumPy 2.0. Use `numpy.float64` instead.
  --> src/mdtest_snippet.py:56:5
   |
56 |     np.float_
   |     ^^^^^^^^^
help: Replace with `numpy.float64`
   |
55 |     # snapshot: numpy2-deprecation
   -     np.float_
56 +     np.float64
57 |
   |


error[NPY201]: `np.geterrobj` will be removed in NumPy 2.0. Use the `np.errstate` context manager instead.
  --> src/mdtest_snippet.py:59:5
   |
59 |     np.geterrobj
   |     ^^^^^^^^^^^^


error[NPY201]: `np.Inf` will be removed in NumPy 2.0. Use `numpy.inf` instead.
  --> src/mdtest_snippet.py:62:5
   |
62 |     np.Inf
   |     ^^^^^^
help: Replace with `numpy.inf`
   |
61 |     # snapshot: numpy2-deprecation
   -     np.Inf
62 +     np.inf
63 |
   |


error[NPY201]: `np.Infinity` will be removed in NumPy 2.0. Use `numpy.inf` instead.
  --> src/mdtest_snippet.py:65:5
   |
65 |     np.Infinity
   |     ^^^^^^^^^^^
help: Replace with `numpy.inf`
   |
64 |     # snapshot: numpy2-deprecation
   -     np.Infinity
65 +     np.inf
66 |
   |


error[NPY201]: `np.infty` will be removed in NumPy 2.0. Use `numpy.inf` instead.
  --> src/mdtest_snippet.py:68:5
   |
68 |     np.infty
   |     ^^^^^^^^
help: Replace with `numpy.inf`
   |
67 |     # snapshot: numpy2-deprecation
   -     np.infty
68 +     np.inf
69 |
   |
```

<!-- fmt:on -->

Some scalar-type queries have no replacement. `issubclass_` can use the Python builtin, while
other aliases still resolve to NumPy.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.issctype

    # snapshot: numpy2-deprecation
    np.issubclass_(np.int32, np.integer)

    # snapshot: numpy2-deprecation
    np.issubsctype

    # snapshot: numpy2-deprecation
    np.mat

    # snapshot: numpy2-deprecation
    np.maximum_sctype

```

```snapshot
error[NPY201]: `np.issctype` will be removed without replacement in NumPy 2.0
  --> src/mdtest_snippet.py:71:5
   |
71 |     np.issctype
   |     ^^^^^^^^^^^


error[NPY201]: `np.issubclass_` will be removed in NumPy 2.0. Use `issubclass` instead.
  --> src/mdtest_snippet.py:74:5
   |
74 |     np.issubclass_(np.int32, np.integer)
   |     ^^^^^^^^^^^^^^
help: Replace with `issubclass`
   |
73 |     # snapshot: numpy2-deprecation
   -     np.issubclass_(np.int32, np.integer)
74 +     issubclass(np.int32, np.integer)
75 |
   |


error[NPY201]: `np.issubsctype` will be removed in NumPy 2.0. Use `numpy.issubdtype` instead.
  --> src/mdtest_snippet.py:77:5
   |
77 |     np.issubsctype
   |     ^^^^^^^^^^^^^^
help: Replace with `numpy.issubdtype`
   |
76 |     # snapshot: numpy2-deprecation
   -     np.issubsctype
77 +     np.issubdtype
78 |
   |


error[NPY201]: `np.mat` will be removed in NumPy 2.0. Use `numpy.asmatrix` instead.
  --> src/mdtest_snippet.py:80:5
   |
80 |     np.mat
   |     ^^^^^^
help: Replace with `numpy.asmatrix`
   |
79 |     # snapshot: numpy2-deprecation
   -     np.mat
80 +     np.asmatrix
81 |
   |


error[NPY201]: `np.maximum_sctype` will be removed without replacement in NumPy 2.0
  --> src/mdtest_snippet.py:83:5
   |
83 |     np.maximum_sctype
   |     ^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

NaN aliases are renamed, while `nbytes` requires a manual dtype property lookup. Negative
constants are replaced by an expression or a literal.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.NaN

    # snapshot: numpy2-deprecation
    np.nbytes[np.int64]

    # snapshot: numpy2-deprecation
    np.NINF

    # snapshot: numpy2-deprecation
    np.NZERO

```

```snapshot
error[NPY201]: `np.NaN` will be removed in NumPy 2.0. Use `numpy.nan` instead.
  --> src/mdtest_snippet.py:86:5
   |
86 |     np.NaN
   |     ^^^^^^
help: Replace with `numpy.nan`
   |
85 |     # snapshot: numpy2-deprecation
   -     np.NaN
86 +     np.nan
87 |
   |


error[NPY201]: `np.nbytes` will be removed in NumPy 2.0. Use `np.dtype(<dtype>).itemsize` instead.
  --> src/mdtest_snippet.py:89:5
   |
89 |     np.nbytes[np.int64]
   |     ^^^^^^^^^


error[NPY201]: `np.NINF` will be removed in NumPy 2.0. Use `-np.inf` instead.
  --> src/mdtest_snippet.py:92:5
   |
92 |     np.NINF
   |     ^^^^^^^
help: Replace with `-np.inf`
   |
91 |     # snapshot: numpy2-deprecation
   -     np.NINF
92 +     -np.inf
93 |
   |


error[NPY201]: `np.NZERO` will be removed in NumPy 2.0. Use `-0.0` instead.
  --> src/mdtest_snippet.py:95:5
   |
95 |     np.NZERO
   |     ^^^^^^^^
help: Replace with `-0.0`
   |
94 |     # snapshot: numpy2-deprecation
   -     np.NZERO
95 +     -0.0
96 |
   |
```

<!-- fmt:on -->

Long dtype aliases and another NaN spelling have supported replacements; `lookfor` directs the
reader to NumPy’s documentation.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.longcomplex(12+34j)

    # snapshot: numpy2-deprecation
    np.longfloat(12+34j)

    # snapshot: numpy2-deprecation
    np.lookfor

    # snapshot: numpy2-deprecation
    np.NAN

```

```snapshot
error[NPY201]: `np.longcomplex` will be removed in NumPy 2.0. Use `numpy.clongdouble` instead.
  --> src/mdtest_snippet.py:98:5
   |
98 |     np.longcomplex(12+34j)
   |     ^^^^^^^^^^^^^^
help: Replace with `numpy.clongdouble`
   |
97 |     # snapshot: numpy2-deprecation
   -     np.longcomplex(12+34j)
98 +     np.clongdouble(12+34j)
99 |
   |


error[NPY201]: `np.longfloat` will be removed in NumPy 2.0. Use `numpy.longdouble` instead.
   --> src/mdtest_snippet.py:101:5
    |
101 |     np.longfloat(12+34j)
    |     ^^^^^^^^^^^^
help: Replace with `numpy.longdouble`
    |
100 |     # snapshot: numpy2-deprecation
    -     np.longfloat(12+34j)
101 +     np.longdouble(12+34j)
102 |
    |


error[NPY201]: `np.lookfor` will be removed in NumPy 2.0. Search NumPy’s documentation directly.
   --> src/mdtest_snippet.py:104:5
    |
104 |     np.lookfor
    |     ^^^^^^^^^^


error[NPY201]: `np.NAN` will be removed in NumPy 2.0. Use `numpy.nan` instead.
   --> src/mdtest_snippet.py:107:5
    |
107 |     np.NAN
    |     ^^^^^^
help: Replace with `numpy.nan`
    |
106 |     # snapshot: numpy2-deprecation
    -     np.NAN
107 +     np.nan
108 |
    |
```

<!-- fmt:on -->

A deprecated import inside an `ImportError` or `ModuleNotFoundError` fallback is left unchanged
when the `try` branch imports its supported replacement.

<!-- fmt:off -->

```py
    try:
        from numpy.lib.npyio import DataSource
    except ImportError:
        from numpy import DataSource

    DataSource("foo").abspath()  # fine (`except ImportError` branch)

    try:
        from numpy.rec import format_parser
        from numpy import clongdouble
    except ModuleNotFoundError:
        from numpy import format_parser
        from numpy import longcomplex as clongdouble

    format_parser("foo")  # fine (`except ModuleNotFoundError` branch)
    clongdouble(42)  # fine (`except ModuleNotFoundError` branch)

```

<!-- fmt:on -->

## More removed APIs and attribute fallbacks

Other removed members are also reported without a replacement.

<!-- fmt:off -->

```py
def func():
    import numpy as np

    # snapshot: numpy2-deprecation
    np.obj2sctype(int)

```

```snapshot
error[NPY201]: `np.obj2sctype` will be removed without replacement in NumPy 2.0
 --> src/mdtest_snippet.py:5:5
  |
5 |     np.obj2sctype(int)
  |     ^^^^^^^^^^^^^
```

<!-- fmt:on -->

Positive infinity is renamed within NumPy, while positive zero becomes a literal. The
record-reading helpers require manual replacements.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.PINF

    # snapshot: numpy2-deprecation
    np.PZERO

    # snapshot: numpy2-deprecation
    np.recfromcsv

    # snapshot: numpy2-deprecation
    np.recfromtxt

```

```snapshot
error[NPY201]: `np.PINF` will be removed in NumPy 2.0. Use `numpy.inf` instead.
 --> src/mdtest_snippet.py:8:5
  |
8 |     np.PINF
  |     ^^^^^^^
help: Replace with `numpy.inf`
  |
7 |     # snapshot: numpy2-deprecation
  -     np.PINF
8 +     np.inf
9 |
  |


error[NPY201]: `np.PZERO` will be removed in NumPy 2.0. Use `0.0` instead.
  --> src/mdtest_snippet.py:11:5
   |
11 |     np.PZERO
   |     ^^^^^^^^
help: Replace with `0.0`
   |
10 |     # snapshot: numpy2-deprecation
   -     np.PZERO
11 +     0.0
12 |
   |


error[NPY201]: `np.recfromcsv` will be removed in NumPy 2.0. Use `np.genfromtxt` with comma delimiter instead.
  --> src/mdtest_snippet.py:14:5
   |
14 |     np.recfromcsv
   |     ^^^^^^^^^^^^^


error[NPY201]: `np.recfromtxt` will be removed in NumPy 2.0. Use `np.genfromtxt` instead.
  --> src/mdtest_snippet.py:17:5
   |
17 |     np.recfromtxt
   |     ^^^^^^^^^^^^^
```

<!-- fmt:on -->

A supported NumPy alias can be renamed directly; a standard-library replacement receives a new
import.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.round_(12.34)

    # snapshot: numpy2-deprecation
    np.safe_eval

```

```snapshot
error[NPY201]: `np.round_` will be removed in NumPy 2.0. Use `numpy.round` instead.
  --> src/mdtest_snippet.py:20:5
   |
20 |     np.round_(12.34)
   |     ^^^^^^^^^
help: Replace with `numpy.round`
   |
19 |     # snapshot: numpy2-deprecation
   -     np.round_(12.34)
20 +     np.round(12.34)
21 |
   |


error[NPY201]: `np.safe_eval` will be removed in NumPy 2.0. Use `ast.literal_eval` instead.
  --> src/mdtest_snippet.py:23:5
   |
23 |     np.safe_eval
   |     ^^^^^^^^^^^^
help: Replace with `ast.literal_eval`
   |
1  + from ast import literal_eval
2  | def func():
--------------------------------------------------------------------------------
23 |     # snapshot: numpy2-deprecation
   -     np.safe_eval
24 +     literal_eval
25 |
   |
```

<!-- fmt:on -->

Removed scalar-type and configuration APIs receive guidance or a no-replacement diagnostic.
`set_numeric_ops` is not reported by this rule.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.sctype2char

    # snapshot: numpy2-deprecation
    np.sctypes

    # snapshot: numpy2-deprecation
    np.seterrobj

    np.set_numeric_ops

    # snapshot: numpy2-deprecation
    np.set_string_function

```

```snapshot
error[NPY201]: `np.sctype2char` will be removed without replacement in NumPy 2.0
  --> src/mdtest_snippet.py:26:5
   |
26 |     np.sctype2char
   |     ^^^^^^^^^^^^^^


error[NPY201]: `np.sctypes` will be removed without replacement in NumPy 2.0
  --> src/mdtest_snippet.py:29:5
   |
29 |     np.sctypes
   |     ^^^^^^^^^^


error[NPY201]: `np.seterrobj` will be removed in NumPy 2.0. Use the `np.errstate` context manager instead.
  --> src/mdtest_snippet.py:32:5
   |
32 |     np.seterrobj
   |     ^^^^^^^^^^^^


error[NPY201]: `np.set_string_function` will be removed in NumPy 2.0. Use `np.set_printoptions` for custom printing of NumPy objects.
  --> src/mdtest_snippet.py:37:5
   |
37 |     np.set_string_function
   |     ^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

Other dtype, text, inspection, and tracing aliases can be renamed or imported from their supported
module.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.singlecomplex(12+1j)

    # snapshot: numpy2-deprecation
    np.string_("asdf")

    # snapshot: numpy2-deprecation
    np.source

    # snapshot: numpy2-deprecation
    np.tracemalloc_domain

    # snapshot: numpy2-deprecation
    np.unicode_("asf")

```

```snapshot
error[NPY201]: `np.singlecomplex` will be removed in NumPy 2.0. Use `numpy.complex64` instead.
  --> src/mdtest_snippet.py:40:5
   |
40 |     np.singlecomplex(12+1j)
   |     ^^^^^^^^^^^^^^^^
help: Replace with `numpy.complex64`
   |
39 |     # snapshot: numpy2-deprecation
   -     np.singlecomplex(12+1j)
40 +     np.complex64(12+1j)
41 |
   |


error[NPY201]: `np.string_` will be removed in NumPy 2.0. Use `numpy.bytes_` instead.
  --> src/mdtest_snippet.py:43:5
   |
43 |     np.string_("asdf")
   |     ^^^^^^^^^^
help: Replace with `numpy.bytes_`
   |
42 |     # snapshot: numpy2-deprecation
   -     np.string_("asdf")
43 +     np.bytes_("asdf")
44 |
   |


error[NPY201]: `np.source` will be removed in NumPy 2.0. Use `inspect.getsource` instead.
  --> src/mdtest_snippet.py:46:5
   |
46 |     np.source
   |     ^^^^^^^^^
help: Replace with `inspect.getsource`
   |
1  + from inspect import getsource
2  | def func():
--------------------------------------------------------------------------------
46 |     # snapshot: numpy2-deprecation
   -     np.source
47 +     getsource
48 |
   |


error[NPY201]: `np.tracemalloc_domain` will be removed in NumPy 2.0. Use `numpy.lib.tracemalloc_domain` instead.
  --> src/mdtest_snippet.py:49:5
   |
49 |     np.tracemalloc_domain
   |     ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `numpy.lib.tracemalloc_domain`
   |
1  + from numpy.lib import tracemalloc_domain
2  | def func():
--------------------------------------------------------------------------------
49 |     # snapshot: numpy2-deprecation
   -     np.tracemalloc_domain
50 +     tracemalloc_domain
51 |
   |


error[NPY201]: `np.unicode_` will be removed in NumPy 2.0. Use `numpy.str_` instead.
  --> src/mdtest_snippet.py:52:5
   |
52 |     np.unicode_("asf")
   |     ^^^^^^^^^^^
help: Replace with `numpy.str_`
   |
51 |     # snapshot: numpy2-deprecation
   -     np.unicode_("asf")
52 +     np.str_("asf")
53 |
   |
```

<!-- fmt:on -->

Variable inspection requires a manual migration; array stacking, reductions, and products have
supported aliases.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.who()

    # snapshot: numpy2-deprecation
    np.row_stack(([1,2], [3,4]))

    # snapshot: numpy2-deprecation
    np.alltrue([True, True])

    # snapshot: numpy2-deprecation
    np.sometrue([True, False])

    # snapshot: numpy2-deprecation
    np.cumproduct([1, 2, 3])

    # snapshot: numpy2-deprecation
    np.product([1, 2, 3])

```

```snapshot
error[NPY201]: `np.who` will be removed in NumPy 2.0. Use an IDE variable explorer or `locals()` instead.
  --> src/mdtest_snippet.py:55:5
   |
55 |     np.who()
   |     ^^^^^^


error[NPY201]: `np.row_stack` will be removed in NumPy 2.0. Use `numpy.vstack` instead.
  --> src/mdtest_snippet.py:58:5
   |
58 |     np.row_stack(([1,2], [3,4]))
   |     ^^^^^^^^^^^^
help: Replace with `numpy.vstack`
   |
57 |     # snapshot: numpy2-deprecation
   -     np.row_stack(([1,2], [3,4]))
58 +     np.vstack(([1,2], [3,4]))
59 |
   |


error[NPY201]: `np.alltrue` will be removed in NumPy 2.0. Use `numpy.all` instead.
  --> src/mdtest_snippet.py:61:5
   |
61 |     np.alltrue([True, True])
   |     ^^^^^^^^^^
help: Replace with `numpy.all`
   |
60 |     # snapshot: numpy2-deprecation
   -     np.alltrue([True, True])
61 +     np.all([True, True])
62 |
   |


error[NPY201]: `np.sometrue` will be removed in NumPy 2.0. Use `numpy.any` instead.
  --> src/mdtest_snippet.py:64:5
   |
64 |     np.sometrue([True, False])
   |     ^^^^^^^^^^^
help: Replace with `numpy.any`
   |
63 |     # snapshot: numpy2-deprecation
   -     np.sometrue([True, False])
64 +     np.any([True, False])
65 |
   |


error[NPY201]: `np.cumproduct` will be removed in NumPy 2.0. Use `numpy.cumprod` instead.
  --> src/mdtest_snippet.py:67:5
   |
67 |     np.cumproduct([1, 2, 3])
   |     ^^^^^^^^^^^^^
help: Replace with `numpy.cumprod`
   |
66 |     # snapshot: numpy2-deprecation
   -     np.cumproduct([1, 2, 3])
67 +     np.cumprod([1, 2, 3])
68 |
   |


error[NPY201]: `np.product` will be removed in NumPy 2.0. Use `numpy.prod` instead.
  --> src/mdtest_snippet.py:70:5
   |
70 |     np.product([1, 2, 3])
   |     ^^^^^^^^^^
help: Replace with `numpy.prod`
   |
69 |     # snapshot: numpy2-deprecation
   -     np.product([1, 2, 3])
70 +     np.prod([1, 2, 3])
71 |
   |
```

<!-- fmt:on -->

`trapezoid` is a NumPy 2.0-only replacement, so renaming `trapz` is unsafe. `in1d` requires a
manual migration that accounts for output shape.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.trapz([1, 2, 3])

    # snapshot: numpy2-deprecation
    np.in1d([1, 2], [1, 3, 5])

```

```snapshot
error[NPY201]: `np.trapz` will be removed in NumPy 2.0. Use `numpy.trapezoid` on NumPy 2.0, or ignore this warning on earlier versions.
  --> src/mdtest_snippet.py:73:5
   |
73 |     np.trapz([1, 2, 3])
   |     ^^^^^^^^
help: Replace with `numpy.trapezoid` (requires NumPy 2.0 or greater)
   |
72 |     # snapshot: numpy2-deprecation
   -     np.trapz([1, 2, 3])
73 +     np.trapezoid([1, 2, 3])
74 |
   |
note: This is an unsafe fix and may change runtime behavior


error[NPY201]: `np.in1d` will be removed in NumPy 2.0. Use `np.isin` instead. Unlike `np.in1d`, `np.isin` preserves the shape of its input, so `np.in1d(ar1, ar2)` is equivalent to `np.isin(ar1, ar2).ravel()`.
  --> src/mdtest_snippet.py:76:5
   |
76 |     np.in1d([1, 2], [1, 3, 5])
   |     ^^^^^^^
```

<!-- fmt:on -->

Exception classes move to `numpy.exceptions` and receive imports. The character-array comparison
resolves through the existing NumPy module alias.

<!-- fmt:off -->

```py
    # snapshot: numpy2-deprecation
    np.AxisError

    # snapshot: numpy2-deprecation
    np.ComplexWarning

    # snapshot: numpy2-deprecation
    np.compare_chararrays

```

```snapshot
error[NPY201]: `np.AxisError` will be removed in NumPy 2.0. Use `numpy.exceptions.AxisError` instead.
  --> src/mdtest_snippet.py:79:5
   |
79 |     np.AxisError
   |     ^^^^^^^^^^^^
help: Replace with `numpy.exceptions.AxisError`
   |
1  + from numpy.exceptions import AxisError
2  | def func():
--------------------------------------------------------------------------------
79 |     # snapshot: numpy2-deprecation
   -     np.AxisError
80 +     AxisError
81 |
   |


error[NPY201]: `np.ComplexWarning` will be removed in NumPy 2.0. Use `numpy.exceptions.ComplexWarning` instead.
  --> src/mdtest_snippet.py:82:5
   |
82 |     np.ComplexWarning
   |     ^^^^^^^^^^^^^^^^^
help: Replace with `numpy.exceptions.ComplexWarning`
   |
1  + from numpy.exceptions import ComplexWarning
2  | def func():
--------------------------------------------------------------------------------
82 |     # snapshot: numpy2-deprecation
   -     np.ComplexWarning
83 +     ComplexWarning
84 |
   |


error[NPY201]: `np.compare_chararrays` will be removed in NumPy 2.0. Use `numpy.char.compare_chararrays` instead.
  --> src/mdtest_snippet.py:85:5
   |
85 |     np.compare_chararrays
   |     ^^^^^^^^^^^^^^^^^^^^^
help: Replace with `numpy.char.compare_chararrays`
   |
84 |     # snapshot: numpy2-deprecation
   -     np.compare_chararrays
85 +     np.char.compare_chararrays
86 |
   |
```

<!-- fmt:on -->

A deprecated access remains reported if a fallback catches the wrong exception or if the `try`
body never accessed its supported replacement.

<!-- fmt:off -->

```py
    try:
        np.all([True, True])
    except TypeError:
        # snapshot: numpy2-deprecation
        np.alltrue([True, True])  # Should emit a warning here (`except TypeError`, not `except AttributeError`)

    try:
        np.anyyyy([True, True])
    except AttributeError:
        # snapshot: numpy2-deprecation
        np.sometrue([True, True])  # Should emit a warning here
                                   # (must have an attribute access of the undeprecated name in the `try` body for it to be ignored)

```

```snapshot
error[NPY201]: `np.alltrue` will be removed in NumPy 2.0. Use `numpy.all` instead.
  --> src/mdtest_snippet.py:91:9
   |
91 |         np.alltrue([True, True])  # Should emit a warning here (`except TypeError`, not `except AttributeError`)
   |         ^^^^^^^^^^
help: Replace with `numpy.all`
   |
90 |         # snapshot: numpy2-deprecation
   -         np.alltrue([True, True])  # Should emit a warning here (`except TypeError`, not `except AttributeError`)
91 +         np.all([True, True])  # Should emit a warning here (`except TypeError`, not `except AttributeError`)
92 |
   |


error[NPY201]: `np.sometrue` will be removed in NumPy 2.0. Use `numpy.any` instead.
  --> src/mdtest_snippet.py:97:9
   |
97 |         np.sometrue([True, True])  # Should emit a warning here
   |         ^^^^^^^^^^^
help: Replace with `numpy.any`
   |
96 |         # snapshot: numpy2-deprecation
   -         np.sometrue([True, True])  # Should emit a warning here
97 +         np.any([True, True])  # Should emit a warning here
98 |                                    # (must have an attribute access of the undeprecated name in the `try` body for it to be ignored)
   |
```

<!-- fmt:on -->

A matching `AttributeError` fallback is left unchanged when the `try` branch accesses the
nondeprecated attribute.

<!-- fmt:off -->

```py
    try:
        exc = np.exceptions.ComplexWarning
    except AttributeError:
        exc = np.ComplexWarning   # `except AttributeError` means that this is okay

    raise exc

```

<!-- fmt:on -->
