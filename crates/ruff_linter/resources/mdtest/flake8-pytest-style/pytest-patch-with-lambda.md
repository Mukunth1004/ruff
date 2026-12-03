# `pytest-patch-with-lambda` (`PT008`)

```toml
target-version = "py315"
lint.select = ["PT008"]
```

## Constant patch values

A lambda that returns a constant can be replaced by the patch API’s `return_value` argument. Ruff
recognizes both `mocker` and `module_mocker`, for `patch` and `patch.object`.

Other replacement values, explicit `return_value`, and lambdas that use one of their arguments are
not reported.

<!-- fmt:off -->

```py
mocker.patch("module.name", not_lambda)
module_mocker.patch("module.name", not_lambda)
mocker.patch.object(obj, "attr", not_lambda)
module_mocker.patch.object(obj, "attr", not_lambda)

mocker.patch("module.name", return_value=None)
module_mocker.patch("module.name", return_value=None)
mocker.patch.object(obj, "attr", return_value=None)
module_mocker.patch.object(obj, "attr", return_value=None)

mocker.patch("module.name", lambda x, y: x)
module_mocker.patch("module.name", lambda x, y: x)
mocker.patch.object(obj, "attr", lambda x, y: x)
module_mocker.patch.object(obj, "attr", lambda x, y: x)

mocker.patch("module.name", lambda *args: args)
module_mocker.patch("module.name", lambda *args: args)
mocker.patch.object(obj, "attr", lambda *args: args)
module_mocker.patch.object(obj, "attr", lambda *args: args)

mocker.patch("module.name", lambda **kwargs: kwargs)
module_mocker.patch("module.name", lambda **kwargs: kwargs)
mocker.patch.object(obj, "attr", lambda **kwargs: kwargs)
module_mocker.patch.object(obj, "attr", lambda **kwargs: kwargs)

mocker.patch("module.name", lambda x, /, y: x)
module_mocker.patch("module.name", lambda x, /, y: x)
mocker.patch.object(obj, "attr", lambda x, /, y: x)
module_mocker.patch.object(obj, "attr", lambda x, /, y: x)

```

<!-- fmt:on -->

A parameterless lambda returning `None` is reported for each patch receiver.

<!-- fmt:off -->

```py
# snapshot: pytest-patch-with-lambda
mocker.patch("module.name", lambda: None)
# snapshot: pytest-patch-with-lambda
module_mocker.patch("module.name", lambda: None)
# snapshot: pytest-patch-with-lambda
mocker.patch.object(obj, "attr", lambda: None)
# snapshot: pytest-patch-with-lambda
module_mocker.patch.object(obj, "attr", lambda: None)

```

```snapshot
error[PT008]: Use `return_value=` instead of patching with `lambda`
  --> src/mdtest_snippet.py:32:1
   |
32 | mocker.patch("module.name", lambda: None)
   | ^^^^^^^^^^^^


error[PT008]: Use `return_value=` instead of patching with `lambda`
  --> src/mdtest_snippet.py:34:1
   |
34 | module_mocker.patch("module.name", lambda: None)
   | ^^^^^^^^^^^^^^^^^^^


error[PT008]: Use `return_value=` instead of patching with `lambda`
  --> src/mdtest_snippet.py:36:1
   |
36 | mocker.patch.object(obj, "attr", lambda: None)
   | ^^^^^^^^^^^^^^^^^^^


error[PT008]: Use `return_value=` instead of patching with `lambda`
  --> src/mdtest_snippet.py:38:1
   |
38 | module_mocker.patch.object(obj, "attr", lambda: None)
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
```

<!-- fmt:on -->

The same check applies when the lambda accepts ordinary or variadic arguments but does not use
them in its return value.

<!-- fmt:off -->

```py
# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
mocker.patch("module.name", lambda x, y: None)
# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
module_mocker.patch("module.name", lambda x, y: None)
# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
mocker.patch.object(obj, "attr", lambda x, y: None)
# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
module_mocker.patch.object(obj, "attr", lambda x, y: None)

# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
mocker.patch("module.name", lambda *args, **kwargs: None)
# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
module_mocker.patch("module.name", lambda *args, **kwargs: None)
# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
mocker.patch.object(obj, "attr", lambda *args, **kwargs: None)
# error: [pytest-patch-with-lambda] "Use `return_value=` instead of patching with `lambda`"
module_mocker.patch.object(obj, "attr", lambda *args, **kwargs: None)

```

<!-- fmt:on -->
