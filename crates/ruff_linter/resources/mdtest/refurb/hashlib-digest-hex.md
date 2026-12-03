# `hashlib-digest-hex` (`FURB181`)

```toml
target-version = "py315"
lint.select = ["FURB181"]
```

## Hexadecimal hash digests

A recognized hashlib constructor followed by `.digest().hex()` can use `.hexdigest()` directly.
The ordinary replacement is safe.

<!-- fmt:off -->

```py
import hashlib
from hashlib import (
    blake2b,
    blake2s,
    md5,
    sha1,
    sha3_224,
    sha3_256,
    sha3_384,
    sha3_512,
    sha224,
)
from hashlib import sha256
from hashlib import sha256 as hash_algo
from hashlib import sha384, sha512, shake_128, shake_256

```

<!-- fmt:on -->

<!-- fmt:off -->

```py
# snapshot: hashlib-digest-hex
blake2b().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
blake2s().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
md5().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha1().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha224().digest().hex()
# snapshot: hashlib-digest-hex
sha256().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha384().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha3_224().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha3_256().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha3_384().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha3_512().digest().hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
sha512().digest().hex()
# snapshot: hashlib-digest-hex
shake_128().digest(10).hex()
# error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
shake_256().digest(10).hex()

```

```snapshot
error[FURB181]: Use of hashlib's `.digest().hex()`
  --> src/mdtest_snippet.py:18:1
   |
18 | blake2b().digest().hex()
   | ^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `.hexdigest()`
   |
17 | # snapshot: hashlib-digest-hex
   - blake2b().digest().hex()
18 + blake2b().hexdigest()
19 | # error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
   |


error[FURB181]: Use of hashlib's `.digest().hex()`
  --> src/mdtest_snippet.py:28:1
   |
28 | sha256().digest().hex()
   | ^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `.hexdigest()`
   |
27 | # snapshot: hashlib-digest-hex
   - sha256().digest().hex()
28 + sha256().hexdigest()
29 | # error: [hashlib-digest-hex] "Use of hashlib's `.digest().hex()`"
   |


error[FURB181]: Use of hashlib's `.digest().hex()`
  --> src/mdtest_snippet.py:42:1
   |
42 | shake_128().digest(10).hex()
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `.hexdigest()`
```

<!-- fmt:on -->

`shake` digests require a length argument, so those calls are reported without a fix. Qualified
constructors, constructor arguments, and imported aliases receive the same safe rewrite.

<!-- fmt:off -->

```py
# snapshot: hashlib-digest-hex
hashlib.sha256().digest().hex()

# snapshot: hashlib-digest-hex
sha256(b"text").digest().hex()

# snapshot: hashlib-digest-hex
hash_algo().digest().hex()

```

```snapshot
error[FURB181]: Use of hashlib's `.digest().hex()`
  --> src/mdtest_snippet.py:47:1
   |
47 | hashlib.sha256().digest().hex()
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `.hexdigest()`
   |
46 | # snapshot: hashlib-digest-hex
   - hashlib.sha256().digest().hex()
47 + hashlib.sha256().hexdigest()
48 |
   |


error[FURB181]: Use of hashlib's `.digest().hex()`
  --> src/mdtest_snippet.py:50:1
   |
50 | sha256(b"text").digest().hex()
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `.hexdigest()`
   |
49 | # snapshot: hashlib-digest-hex
   - sha256(b"text").digest().hex()
50 + sha256(b"text").hexdigest()
51 |
   |


error[FURB181]: Use of hashlib's `.digest().hex()`
  --> src/mdtest_snippet.py:53:1
   |
53 | hash_algo().digest().hex()
   | ^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `.hexdigest()`
   |
52 | # snapshot: hashlib-digest-hex
   - hash_algo().digest().hex()
53 + hash_algo().hexdigest()
54 |
   |
```

<!-- fmt:on -->

A hash stored in a separate name is not yet recognized. Other uses of `digest`, `hex`, or a custom
hash class are left unchanged.

<!-- fmt:off -->

```py
h = sha256()
h.digest().hex()


# these will not

sha256().digest()
sha256().digest().hex("_")
sha256().digest().hex(bytes_per_sep=4)
sha256().hexdigest()

class Hash:
    def digest(self) -> bytes:
        return b""


Hash().digest().hex()

```

<!-- fmt:on -->

A comment removed from inside the method chain makes the fix unsafe.

<!-- fmt:off -->

```py
hashed = (
    # snapshot: hashlib-digest-hex
    sha512(b"some data")
    .digest(
        # text
    )
    .hex()
)
```

```snapshot
error[FURB181]: Use of hashlib's `.digest().hex()`
  --> src/mdtest_snippet.py:75:5
   |
75 | /     sha512(b"some data")
76 | |     .digest(
77 | |         # text
78 | |     )
79 | |     .hex()
   | |__________^
help: Replace with `.hexdigest()`
   |
74 |     # snapshot: hashlib-digest-hex
   -     sha512(b"some data")
   -     .digest(
   -         # text
   -     )
   -     .hex()
75 +     sha512(b"some data").hexdigest()
76 | )
   |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->
