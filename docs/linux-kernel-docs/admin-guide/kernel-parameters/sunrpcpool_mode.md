---
title: "The kernel's command-line parameters: sunrpc.pool_mode="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=sunrpc.pool_mode%3D,-%5BNFS%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: sunrpc.pool_mode=

```
sunrpc.pool_mode=
                [NFS]
                Control how the NFS server code allocates CPUs to
                service thread pools.  Depending on how many NICs
                you have and where their interrupts are bound, this
                option will affect which CPUs will do NFS serving.
                Note: this parameter cannot be changed while the
                NFS server is running.

                auto        the server chooses an appropriate mode
                            automatically using heuristics
                global      a single global pool contains all CPUs
                percpu      one pool for each CPU
                pernode     one pool for each NUMA node (equivalent
                            to global on non-NUMA machines)
```
