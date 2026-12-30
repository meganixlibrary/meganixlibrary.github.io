---
title: "The kernel's command-line parameters: deferred_probe_timeout="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=deferred_probe_timeout%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: deferred_probe_timeout=

```
deferred_probe_timeout=
                [KNL] Debugging option to set a timeout in seconds for
                deferred probe to give up waiting on dependencies to
                probe. Only specific dependencies (subsystems or
                drivers) that have opted in will be ignored. A timeout
                of 0 will timeout at the end of initcalls. If the time
                out hasn't expired, it'll be restarted by each
                successful driver registration. This option will also
                dump out devices still on the deferred probe list after
                retrying.
```
