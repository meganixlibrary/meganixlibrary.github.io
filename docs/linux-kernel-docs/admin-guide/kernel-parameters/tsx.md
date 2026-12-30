---
title: "The kernel's command-line parameters: tsx="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tsx%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tsx=

```
tsx=            [X86] Control Transactional Synchronization
                Extensions (TSX) feature in Intel processors that
                support TSX control.

                This parameter controls the TSX feature. The options are:

                on      - Enable TSX on the system. Although there are
                        mitigations for all known security vulnerabilities,
                        TSX has been known to be an accelerator for
                        several previous speculation-related CVEs, and
                        so there may be unknown security risks associated
                        with leaving it enabled.

                off     - Disable TSX on the system. (Note that this
                        option takes effect only on newer CPUs which are
                        not vulnerable to MDS, i.e., have
                        MSR_IA32_ARCH_CAPABILITIES.MDS_NO=1 and which get
                        the new IA32_TSX_CTRL MSR through a microcode
                        update. This new MSR allows for the reliable
                        deactivation of the TSX functionality.)

                auto    - Disable TSX if X86_BUG_TAA is present,
                          otherwise enable TSX on the system.

                Not specifying this option is equivalent to tsx=off.

                See Documentation/admin-guide/hw-vuln/tsx_async_abort.rst
                for more details.
```
