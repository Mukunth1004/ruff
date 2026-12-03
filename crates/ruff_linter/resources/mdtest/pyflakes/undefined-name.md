# `undefined-name` (`F821`)

## Module cache path in Python 3.14

```toml
target-version = "py314"
lint.select = ["F821"]
```

The import system defines `__cached__` in module scope before Python 3.15.

```py
print(__cached__)
```

## Module cache path in Python 3.15

```toml
target-version = "py315"
lint.select = ["F821"]
```

The import system no longer defines `__cached__` in Python 3.15, so `F821` reports uses without a
definition.

```py
print(__cached__)  # error: [undefined-name] "Undefined name `__cached__`"
```

## Notebook-only names in a Python module

```toml
target-version = "py315"
lint.select = ["F821"]
```

A normal Python module does not implicitly define IPython’s `display` helper.

```py
x = 1
# snapshot: undefined-name
display(x)

```

```snapshot
error[F821]: Undefined name `display`
 --> src/mdtest_snippet.py:3:1
  |
3 | display(x)
  | ^^^^^^^
```

## PythonFinalizationError before Python 3.13

```toml
target-version = "py312"
lint.select = ["F821"]
```

`PythonFinalizationError` is not a built-in name in Python 3.12.

```py
# snapshot: undefined-name
PythonFinalizationError
```

```snapshot
error[F821]: Undefined name `PythonFinalizationError`. Consider specifying `requires-python = ">= 3.13"` or `tool.ruff.target-version = "py313"` in your `pyproject.toml` file.
 --> src/mdtest_snippet.py:2:1
  |
2 | PythonFinalizationError
  | ^^^^^^^^^^^^^^^^^^^^^^^
```
