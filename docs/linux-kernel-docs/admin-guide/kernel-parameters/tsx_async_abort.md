---
title: "The kernel's command-line parameters: tsx_async_abort="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=tsx_async_abort%3D,-%5BX86%2CINTEL%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: tsx_async_abort=

```
tsx_async_abort= [X86,INTEL,EARLY] Control mitigation for the TSX Async
                Abort (TAA) vulnerability.

                Similar to Micro-architectural Data Sampling (MDS)
                certain CPUs that support Transactional
                Synchronization Extensions (TSX) are vulnerable to an
                exploit against CPU internal buffers which can forward
                information to a disclosure gadget under certain
                conditions.

                In vulnerable processors, the speculatively forwarded
                data can be used in a cache side channel attack, to
                access data to which the attacker does not have direct
                access.

                This parameter controls the TAA mitigation.  The
                options are:

                full       - Enable TAA mitigation on vulnerable CPUs
                             if TSX is enabled.

                full,nosmt - Enable TAA mitigation and disable SMT on
                             vulnerable CPUs. If TSX is disabled, SMT
                             is not disabled because CPU is not
                             vulnerable to cross-thread TAA attacks.
                off        - Unconditionally disable TAA mitigation

                On MDS-affected machines, tsx_async_abort=off can be
                prevented by an active MDS mitigation as both vulnerabilities
                are mitigated with the same mechanism so in order to disable
                this mitigation, you need to specify mds=off too.

                Not specifying this option is equivalent to
                tsx_async_abort=full.  On CPUs which are MDS affected
                and deploy MDS mitigation, TAA mitigation is not
                required and doesn't provide any additional
                mitigation.

                For details see:
                Documentation/admin-guide/hw-vuln/tsx_async_abort.rst
```
