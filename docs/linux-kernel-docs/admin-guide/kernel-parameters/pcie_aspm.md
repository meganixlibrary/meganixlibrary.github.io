---
title: "The kernel's command-line parameters: pcie_aspm="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pcie_aspm%3D,-%5BPCIE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pcie_aspm=

```
pcie_aspm=      [PCIE] Forcibly enable or ignore PCIe Active State Power
                Management.
        off     Don't touch ASPM configuration at all.  Leave any
                configuration done by firmware unchanged.
        force   Enable ASPM even on devices that claim not to support it.
                WARNING: Forcing ASPM on may cause system lockups.
```
