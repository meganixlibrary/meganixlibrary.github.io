---
title: "The kernel's command-line parameters: sunrpc.tcp_slot_table_entries=, sunrpc.udp_slot_table_entries="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=sunrpc.tcp_slot_table_entries%3D,-sunrpc.udp_slot_table_entries%3D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: sunrpc.tcp_slot_table_entries=, sunrpc.udp_slot_table_entries=

```
sunrpc.tcp_slot_table_entries=
sunrpc.udp_slot_table_entries=
                [NFS,SUNRPC]
                Sets the upper limit on the number of simultaneous
                RPC calls that can be sent from the client to a
                server. Increasing these values may allow you to
                improve throughput, but will also increase the
                amount of memory reserved for use by the client.
```
