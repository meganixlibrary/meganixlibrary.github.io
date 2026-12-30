---
title: "The kernel's command-line parameters: nfs.recover_lost_locks="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nfs.recover_lost_locks%3D,-%5BNFSv4%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nfs.recover_lost_locks=

```
nfs.recover_lost_locks=
                [NFSv4] Attempt to recover locks that were lost due
                to a lease timeout on the server. Please note that
                doing this risks data corruption, since there are
                no guarantees that the file will remain unchanged
                after the locks are lost.
                If you want to enable the kernel legacy behaviour of
                attempting to recover these locks, then set this
                parameter to '1'.
                The default parameter value of '0' causes the kernel
                not to attempt recovery of lost locks.
```
