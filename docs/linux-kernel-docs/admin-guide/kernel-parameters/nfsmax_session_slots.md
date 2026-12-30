---
title: "The kernel's command-line parameters: nfs.max_session_slots="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=nfs.max_session_slots%3D,-%5BNFSv4.1%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: nfs.max_session_slots=

```
nfs.max_session_slots=
                [NFSv4.1] Sets the maximum number of session slots
                the client will attempt to negotiate with the server.
                This limits the number of simultaneous RPC requests
                that the client can send to the NFSv4.1 server.
                Note that there is little point in setting this
                value higher than the max_tcp_slot_table_limit.
```
