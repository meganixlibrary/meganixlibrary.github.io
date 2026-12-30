---
title: "The kernel's command-line parameters: unaligned_vector_speed="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=unaligned_vector_speed%3D,-%5BRISCV%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: unaligned_vector_speed=

```
unaligned_vector_speed=
                [RISCV]
                Format: {slow | fast | unsupported}
                Allow skipping vector unaligned access speed tests. This
                is useful for testing alternative code paths and to skip
                the tests in environments where they run too slowly. All
                CPUs must have the same vector unaligned access speed.
```
