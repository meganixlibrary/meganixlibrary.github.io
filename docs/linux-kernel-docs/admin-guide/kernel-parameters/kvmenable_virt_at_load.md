---
title: "The kernel's command-line parameters: kvm.enable_virt_at_load="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm.enable_virt_at_load%3D%5BKVM%2CARM64%2CLOONGARCH%2CMIPS%2CRISCV%2CX86%5D,-If"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm.enable_virt_at_load=

```
kvm.enable_virt_at_load=[KVM,ARM64,LOONGARCH,MIPS,RISCV,X86]
                If enabled, KVM will enable virtualization in hardware
                when KVM is loaded, and disable virtualization when KVM
                is unloaded (if KVM is built as a module).

                If disabled, KVM will dynamically enable and disable
                virtualization on-demand when creating and destroying
                VMs, i.e. on the 0=>1 and 1=>0 transitions of the
                number of VMs.

                Enabling virtualization at module load avoids potential
                latency for creation of the 0=>1 VM, as KVM serializes
                virtualization enabling across all online CPUs.  The
                "cost" of enabling virtualization when KVM is loaded,
                is that doing so may interfere with using out-of-tree
                hypervisors that want to "own" virtualization hardware.
```
