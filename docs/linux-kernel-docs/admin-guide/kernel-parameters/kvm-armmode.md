---
title: "The kernel's command-line parameters: kvm-arm.mode="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm%2Darm.mode%3D,-%5BKVM%2CARM%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm-arm.mode=

```
kvm-arm.mode=
                [KVM,ARM,EARLY] Select one of KVM/arm64's modes of
                operation.

                none: Forcefully disable KVM.

                nvhe: Standard nVHE-based mode, without support for
                      protected guests.

                protected: Mode with support for guests whose state is
                           kept private from the host, using VHE or
                           nVHE depending on HW support.

                nested: VHE-based mode with support for nested
                        virtualization. Requires at least ARMv8.4
                        hardware (with FEAT_NV2).

                Defaults to VHE/nVHE based on hardware support. Setting
                mode to "protected" will disable kexec and hibernation
                for the host. To force nVHE on VHE hardware, add
                "arm64_sw.hvhe=0 id_aa64mmfr1.vh=0" to the
                command-line.
                "nested" is experimental and should be used with
                extreme caution.
```
