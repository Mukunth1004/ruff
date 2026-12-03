# `custom-type-var-for-self` (`PYI019`)

```toml
target-version = "py315"
lint.select = ["PYI019"]
lint.pep8-naming.classmethod-decorators = ["foo_classmethod"]
```

## Method type parameter

An instance method that uses the same custom type parameter for `self` and its return type can use
`typing.Self` instead.

```pyi
import typing

class F:
    # snapshot: custom-type-var-for-self
    def m[S](self: S) -> S: ...

```

```snapshot
error[PYI019]: Use `Self` instead of custom TypeVar `S`
 --> src/mdtest_snippet.pyi:5:10
  |
5 |     def m[S](self: S) -> S: ...
  |          ^^^^^^^^^^^^^^^^^
help: Replace TypeVar `S` with `Self`
  |
4 |     # snapshot: custom-type-var-for-self
  -     def m[S](self: S) -> S: ...
5 +     def m(self) -> typing.Self: ...
  |
```
