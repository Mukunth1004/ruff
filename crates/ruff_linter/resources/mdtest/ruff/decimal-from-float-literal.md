# `decimal-from-float-literal` (`RUF032`)

```toml
target-version = "py315"
lint.select = ["RUF032"]
```

## Qualified Decimal calls

<!-- fmt:off -->

A `Decimal` created from a float literal can preserve the binary approximation instead of the
intended decimal value. Ruff offers an unsafe replacement with a string literal.

```py
import decimal

```

Integer and string inputs are accepted; a zero float literal is reported.

```py
decimal.Decimal(0)

# snapshot: decimal-from-float-literal
decimal.Decimal(0.0)  # Should error

decimal.Decimal("0.0")
```

```snapshot
error[RUF032]: `Decimal()` called with float literal argument
 --> src/mdtest_snippet.py:6:17
  |
6 | decimal.Decimal(0.0)  # Should error
  |                 ^^^
help: Replace with string literal
  |
5 | # snapshot: decimal-from-float-literal
  - decimal.Decimal(0.0)  # Should error
6 + decimal.Decimal("0.0")  # Should error
7 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The same check applies to a nonzero float.

```py

decimal.Decimal(10)

# snapshot: decimal-from-float-literal
decimal.Decimal(10.0)  # Should error

decimal.Decimal("10.0")
```

```snapshot
error[RUF032]: `Decimal()` called with float literal argument
  --> src/mdtest_snippet.py:13:17
   |
13 | decimal.Decimal(10.0)  # Should error
   |                 ^^^^
help: Replace with string literal
   |
12 | # snapshot: decimal-from-float-literal
   - decimal.Decimal(10.0)  # Should error
13 + decimal.Decimal("10.0")  # Should error
14 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A negated float literal retains its sign in the replacement string.

```py

decimal.Decimal(-10)

# snapshot: decimal-from-float-literal
decimal.Decimal(-10.0)  # Should error

decimal.Decimal("-10.0")
```

```snapshot
error[RUF032]: `Decimal()` called with float literal argument
  --> src/mdtest_snippet.py:20:17
   |
20 | decimal.Decimal(-10.0)  # Should error
   |                 ^^^^^
help: Replace with string literal
   |
19 | # snapshot: decimal-from-float-literal
   - decimal.Decimal(-10.0)  # Should error
20 + decimal.Decimal("-10.0")  # Should error
21 |
   |
note: This is an unsafe fix and may change runtime behavior
```

A variable containing a float is not reported by this literal check.

```py

a = 10.0

decimal.Decimal(a)
```

<!-- fmt:on -->
