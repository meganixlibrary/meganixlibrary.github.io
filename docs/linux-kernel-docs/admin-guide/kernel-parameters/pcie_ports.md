---
title: "The kernel's command-line parameters: pcie_ports="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=pcie_ports%3D,-%5BPCIE%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: pcie_ports=

```
pcie_ports=     [PCIE] PCIe port services handling:
        native  Use native PCIe services (PME, AER, DPC, PCIe hotplug)
                even if the platform doesn't give the OS permission to
                use them.  This may cause conflicts if the platform
                also tries to use these services.
        dpc-native      Use native PCIe service for DPC only.  May
                        cause conflicts if firmware uses AER or DPC.
        compat  Disable native PCIe services (PME, AER, DPC, PCIe
                hotplug).
```
