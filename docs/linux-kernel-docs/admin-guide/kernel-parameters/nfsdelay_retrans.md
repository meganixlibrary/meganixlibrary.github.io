---
title: "The kernel's command-line parameters: nfs.delay_retrans="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nfs.delay_retrans%3D,-%5BNFS%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nfs.delay_retrans=

```
nfs.delay_retrans=
                [NFS] specifies the number of times the NFSv4 client
                retries the request before returning an EAGAIN error,
                after a reply of NFS4ERR_DELAY from the server.
                Only applies if the softerr mount option is enabled,
                and the specified value is >= 0.
```
