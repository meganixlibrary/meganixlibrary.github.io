---
title: "The kernel's command-line parameters: spec_store_bypass_disable="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=spec_store_bypass_disable%3D,-%5BHW%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: spec_store_bypass_disable=

```
spec_store_bypass_disable=
                [HW,EARLY] Control Speculative Store Bypass (SSB) Disable mitigation
                (Speculative Store Bypass vulnerability)

                Certain CPUs are vulnerable to an exploit against a
                a common industry wide performance optimization known
                as "Speculative Store Bypass" in which recent stores
                to the same memory location may not be observed by
                later loads during speculative execution. The idea
                is that such stores are unlikely and that they can
                be detected prior to instruction retirement at the
                end of a particular speculation execution window.

                In vulnerable processors, the speculatively forwarded
                store can be used in a cache side channel attack, for
                example to read memory to which the attacker does not
                directly have access (e.g. inside sandboxed code).

                This parameter controls whether the Speculative Store
                Bypass optimization is used.

                On x86 the options are:

                on      - Unconditionally disable Speculative Store Bypass
                off     - Unconditionally enable Speculative Store Bypass
                auto    - Kernel detects whether the CPU model contains an
                          implementation of Speculative Store Bypass and
                          picks the most appropriate mitigation. If the
                          CPU is not vulnerable, "off" is selected. If the
                          CPU is vulnerable the default mitigation is
                          architecture and Kconfig dependent. See below.
                prctl   - Control Speculative Store Bypass per thread
                          via prctl. Speculative Store Bypass is enabled
                          for a process by default. The state of the control
                          is inherited on fork.
                seccomp - Same as "prctl" above, but all seccomp threads
                          will disable SSB unless they explicitly opt out.

                Default mitigations:
                X86:    "prctl"

                On powerpc the options are:

                on,auto - On Power8 and Power9 insert a store-forwarding
                          barrier on kernel entry and exit. On Power7
                          perform a software flush on kernel entry and
                          exit.
                off     - No action.

                Not specifying this option is equivalent to
                spec_store_bypass_disable=auto.
```
