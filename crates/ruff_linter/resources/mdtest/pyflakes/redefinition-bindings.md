# Redefinition with Pyflakes enabled (`F811`)

```toml
target-version = "py315"
lint.select = ["F"]
```

## Finally assignment

Assignments in `finally` after alternative imports do not produce a redefinition diagnostic.

```py

try:
    from aa import a
except ImportError:
    from bb import a
finally:
    a = 42
print(a)

```

## Class definition after an import

A class that reuses an unused import name redefines that binding.

```py

import fu
# snapshot: redefined-while-unused
class fu:
    pass

```

```snapshot
error[F811]: Redefinition of unused `fu` from line 2
 --> src/mdtest_snippet.py:4:7
  |
2 | import fu
  |        -- previous definition of `fu` here
3 | # snapshot: redefined-while-unused
4 | class fu:
  |       ^^ `fu` redefined here
help: Remove definition: `fu`
```

## Duplicate submodule in one statement

The same dotted submodule imported twice in one statement is reported.

```py

# snapshot: redefined-while-unused
import fu.bar, fu.bar
fu.bar

```

```snapshot
error[F811]: Redefinition of unused `fu.bar` from line 3
 --> src/mdtest_snippet.py:3:16
  |
3 | import fu.bar, fu.bar
  |        ------  ^^^^^^ `fu.bar` redefined here
  |        |
  |        previous definition of `fu.bar` here
help: Remove definition: `fu.bar`
  |
2 | # snapshot: redefined-while-unused
  - import fu.bar, fu.bar
3 + import fu.bar
4 | fu.bar
  |
```

## Duplicate submodule in separate statements

The same check applies to separate import statements.

```py

import fu.bar
# snapshot: redefined-while-unused
import fu.bar
fu.bar

```

```snapshot
error[F811]: Redefinition of unused `fu.bar` from line 2
 --> src/mdtest_snippet.py:4:8
  |
2 | import fu.bar
  |        ------ previous definition of `fu.bar` here
3 | # snapshot: redefined-while-unused
4 | import fu.bar
  |        ^^^^^^ `fu.bar` redefined here
help: Remove definition: `fu.bar`
  |
3 | # snapshot: redefined-while-unused
  - import fu.bar
4 | fu.bar
  |
```

## Repeated submodule alias

Repeating a submodule import with the same alias redefines the first binding.

```py

import fu.bar as baz
# snapshot: redefined-while-unused
import fu.bar as baz
baz

```

```snapshot
error[F811]: Redefinition of unused `baz` from line 2
 --> src/mdtest_snippet.py:4:18
  |
2 | import fu.bar as baz
  |                  --- previous definition of `baz` here
3 | # snapshot: redefined-while-unused
4 | import fu.bar as baz
  |                  ^^^ `baz` redefined here
help: Remove definition: `baz`
  |
3 | # snapshot: redefined-while-unused
  - import fu.bar as baz
4 | baz
  |
```

## Alias and module collision

An ordinary module import can collide with an earlier submodule alias.

```py

import fu.bar as baz
# snapshot: redefined-while-unused
import baz
baz

```

```snapshot
error[F811]: Redefinition of unused `baz` from line 2
 --> src/mdtest_snippet.py:4:8
  |
2 | import fu.bar as baz
  |                  --- previous definition of `baz` here
3 | # snapshot: redefined-while-unused
4 | import baz
  |        ^^^ `baz` redefined here
help: Remove definition: `baz`
```

## Distinct aliases

Different aliases for the same submodule are accepted.

```py

import fu.bar as baz
import fu.bar as bop
baz, bop

```

## Submodule and parent alias

Aliasing a submodule to its parent package name can redefine the existing import.

```py

import foo.baz
# snapshot: redefined-while-unused
import foo.baz as foo
foo

```

```snapshot
error[F811]: Redefinition of unused `foo` from line 2
 --> src/mdtest_snippet.py:4:19
  |
2 | import foo.baz
  |        ------- previous definition of `foo` here
3 | # snapshot: redefined-while-unused
4 | import foo.baz as foo
  |                   ^^^ `foo` redefined here
help: Remove definition: `foo`
  |
3 | # snapshot: redefined-while-unused
  - import foo.baz as foo
4 | foo
  |
```

## Used module binding and local assignment

A local variable does not redefine the used module import.

```py

import fu
def a():
    fu = 3
    return fu
fu

```

## Function body binding

The function name is bound before its body is checked, so the imported name is redefined.

```py

import fu
def fu():  # error: [redefined-while-unused] "Redefinition of unused `fu` from line 2"
    fu
fu

```

## Ordinary reassignment

Plain reassignment is accepted with the full Pyflakes family enabled.

```py
a = 1; a = 2
```

## Deletion after a duplicate import

A later `del os` does not suppress the redefinition diagnostic. Ruff safely removes the second
import and retains the original definition.

```py

def f():
    import os
    # snapshot: redefined-while-unused
    import os

    del os

```

```snapshot
error[F811]: Redefinition of unused `os` from line 3
 --> src/mdtest_snippet.py:5:12
  |
3 |     import os
  |            -- previous definition of `os` here
4 |     # snapshot: redefined-while-unused
5 |     import os
  |            ^^ `os` redefined here
help: Remove definition: `os`
  |
4 |     # snapshot: redefined-while-unused
  -     import os
5 |
  |
```

## Typing overloads

Directly imported and qualified `typing.overload` decorators allow repeated signatures followed by an implementation.

```py

import typing
from typing import overload

@overload
def f(s: None) -> None:
    pass

@overload
def f(s: int) -> int:
    pass

def f(s):
    return s

```

The qualified decorator is recognized in the same file.

```py
@typing.overload
def g(s: None) -> None:
    pass

@typing.overload
def g(s: int) -> int:
    pass

def g(s):
    return s

```

## Aliased typing import

An alias for the `typing` module still identifies the overload signatures and implementation.

```py

import typing as t

@t.overload
def f(s: None) -> None:
    pass

@t.overload
def f(s: int) -> int:
    pass

def f(s):
    return s

```

## Typing extensions overloads

`typing_extensions.overload` is recognized in both imported and qualified forms.

```py

import typing_extensions
from typing_extensions import overload

@overload
def f(s: None) -> None:
    pass

@overload
def f(s: int) -> int:
    pass

def f(s):
    return s

```

The qualified decorator is recognized in the same file.

```py
@typing_extensions.overload
def g(s: None) -> None:
    pass

@typing_extensions.overload
def g(s: int) -> int:
    pass

def g(s):
    return s

```

## Async overloads

Async overload signatures and their implementation are accepted.

```py

from typing import overload

@overload
async def f(s: None) -> None:
    pass

@overload
async def f(s: int) -> int:
    pass

async def f(s):
    return s

```

## Additional decorators

An additional decorator does not stop Ruff from recognizing `overload`.

```py

from typing import overload
dec = lambda f: f

@dec
@overload
def f(x: int) -> int:
    pass

@dec
@overload
def f(x: str) -> str:
    pass

@dec
def f(x): return x

```

## Overloaded methods

Overloaded methods and their implementation are accepted in a class.

```py

from typing import overload

class C:
    @overload
    def f(self, x: int) -> int:
        pass

    @overload
    def f(self, x: str) -> str:
        pass

    def f(self, x): return x

```
