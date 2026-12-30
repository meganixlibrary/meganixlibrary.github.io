---
title: "The kernel's command-line parameters: mds="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=mds%3D,-%5BX86%2CINTEL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: mds=

```
mds=            [X86,INTEL,EARLY]
                Control mitigation for the Micro-architectural Data
                Sampling (MDS) vulnerability.

                Certain CPUs are vulnerable to an exploit against CPU
                internal buffers which can forward information to a
                disclosure gadget under certain conditions.

                In vulnerable processors, the speculatively
                forwarded data can be used in a cache side channel
                attack, to access data to which the attacker does
                not have direct access.

                This parameter controls the MDS mitigation. The
                options are:

                full       - Enable MDS mitigation on vulnerable CPUs
                full,nosmt - Enable MDS mitigation and disable
                             SMT on vulnerable CPUs
                off        - Unconditionally disable MDS mitigation

                On TAA-affected machines, mds=off can be prevented by
                an active TAA mitigation as both vulnerabilities are
                mitigated with the same mechanism so in order to disable
                this mitigation, you need to specify tsx_async_abort=off
                too.

                Not specifying this option is equivalent to
                mds=full.

                For details see: Documentation/admin-guide/hw-vuln/mds.rst
```
