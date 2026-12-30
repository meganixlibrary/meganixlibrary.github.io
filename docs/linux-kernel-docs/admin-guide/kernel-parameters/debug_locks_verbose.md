---
title: "The kernel's command-line parameters: debug_locks_verbose="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=debug_locks_verbose%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: debug_locks_verbose=

```
debug_locks_verbose=
                [KNL] verbose locking self-tests
                Format: <int>
                Print debugging info while doing the locking API
                self-tests.
                Bitmask for the various LOCKTYPE_ tests. Defaults to 0
                (no extra messages), setting it to -1 (all bits set)
                will print _a_lot_ more information - normally only
                useful to lockdep developers.
```
