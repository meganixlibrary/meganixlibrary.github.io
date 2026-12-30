---
title: "The kernel's command-line parameters: kvm-intel.emulate_invalid_guest_state="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=kvm%2Dintel.emulate_invalid_guest_state%3D,-%5BKVM%2CIntel%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: kvm-intel.emulate_invalid_guest_state=

```
kvm-intel.emulate_invalid_guest_state=
                [KVM,Intel] Control whether to emulate invalid guest
                state. Ignored if kvm-intel.enable_unrestricted_guest=1,
                as guest state is never invalid for unrestricted
                guests. This param doesn't apply to nested guests (L2),
                as KVM never emulates invalid L2 guest state.
                Default is 1 (enabled).
```
