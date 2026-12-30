---
title: "The kernel's command-line parameters: sunrpc.min_resvport=, sunrpc.max_resvport="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=sunrpc.min_resvport%3D,-sunrpc.max_resvport%3D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: sunrpc.min_resvport=, sunrpc.max_resvport=

```
sunrpc.min_resvport=
sunrpc.max_resvport=
                [NFS,SUNRPC]
                SunRPC servers often require that client requests
                originate from a privileged port (i.e. a port in the
                range 0 < portnr < 1024).
                An administrator who wishes to reserve some of these
                ports for other uses may adjust the range that the
                kernel's sunrpc client considers to be privileged
                using these two parameters to set the minimum and
                maximum port values.
```
