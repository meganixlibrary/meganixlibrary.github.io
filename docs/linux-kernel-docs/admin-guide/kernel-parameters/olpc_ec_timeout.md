---
title: "The kernel's command-line parameters: olpc_ec_timeout="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=olpc_ec_timeout%3D,-%5BOLPC%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: olpc_ec_timeout=

```
olpc_ec_timeout= [OLPC] ms delay when issuing EC commands
                Rather than timing out after 20 ms if an EC
                command is not properly ACKed, override the length
                of the timeout.  We have interrupts disabled while
                waiting for the ACK, so if this is set too high
                interrupts *may* be lost!
```
