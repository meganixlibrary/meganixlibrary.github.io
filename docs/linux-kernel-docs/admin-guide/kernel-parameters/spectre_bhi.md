---
title: "The kernel's command-line parameters: spectre_bhi="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=spectre_bhi%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: spectre_bhi=

```
spectre_bhi=    [X86] Control mitigation of Branch History Injection
                (BHI) vulnerability.  This setting affects the
                deployment of the HW BHI control and the SW BHB
                clearing sequence.

                on     - (default) Enable the HW or SW mitigation as
                         needed.  This protects the kernel from
                         both syscalls and VMs.
                vmexit - On systems which don't have the HW mitigation
                         available, enable the SW mitigation on vmexit
                         ONLY.  On such systems, the host kernel is
                         protected from VM-originated BHI attacks, but
                         may still be vulnerable to syscall attacks.
                off    - Disable the mitigation.
```
