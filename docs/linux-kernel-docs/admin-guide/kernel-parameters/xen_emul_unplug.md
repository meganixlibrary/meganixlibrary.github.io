---
title: "The kernel's command-line parameters: xen_emul_unplug="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=xen_emul_unplug%3D,-%5BHW%2CX86%2CXEN%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: xen_emul_unplug=

```
xen_emul_unplug=                [HW,X86,XEN,EARLY]
                Unplug Xen emulated devices
                Format: [unplug0,][unplug1]
                ide-disks -- unplug primary master IDE devices
                aux-ide-disks -- unplug non-primary-master IDE devices
                nics -- unplug network devices
                all -- unplug all emulated devices (NICs and IDE disks)
                unnecessary -- unplugging emulated devices is
                        unnecessary even if the host did not respond to
                        the unplug protocol
                never -- do not unplug even if version check succeeds
```
