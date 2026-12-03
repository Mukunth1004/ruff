# `hardcoded-password-string` (`S105`)

```toml
target-version = "py315"
lint.select = ["S105"]
```

## Class passwords

A nonempty hardcoded value assigned to a password-like class attribute is reported. Reusing that
value is accepted.

```py
class MyClass:
    # snapshot: hardcoded-password-string
    password = "s3cr3t"
    safe = password
```

```snapshot
error[S105]: Possible hardcoded password assigned to: "password"
 --> src/mdtest_snippet.py:3:16
  |
3 |     password = "s3cr3t"
  |                ^^^^^^^^
```

Assignments to password-like attributes are checked for each recognized spelling.

```py
# snapshot: hardcoded-password-string
MyClass.password = "s3cr3t"
# error: [hardcoded-password-string] "Possible hardcoded password assigned to: "_pass""
MyClass._pass = "s3cr3t"
# error: [hardcoded-password-string] "Possible hardcoded password assigned to: "passwd""
MyClass.passwd = "s3cr3t"
# error: [hardcoded-password-string] "Possible hardcoded password assigned to: "pwd""
MyClass.pwd = "s3cr3t"
# error: [hardcoded-password-string] "Possible hardcoded password assigned to: "secret""
MyClass.secret = "s3cr3t"
# error: [hardcoded-password-string] "Possible hardcoded password assigned to: "token""
MyClass.token = "s3cr3t"
# error: [hardcoded-password-string] "Possible hardcoded password assigned to: "secrete""
MyClass.secrete = "s3cr3t"

```

```snapshot
error[S105]: Possible hardcoded password assigned to: "password"
 --> src/mdtest_snippet.py:6:20
  |
6 | MyClass.password = "s3cr3t"
  |                    ^^^^^^^^
```
