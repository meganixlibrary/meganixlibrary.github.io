---
title: "The kernel's command-line parameters: spectre_v2="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=spectre_v2%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: spectre_v2=

```
spectre_v2=     [X86,EARLY] Control mitigation of Spectre variant 2
                (indirect branch speculation) vulnerability.
                The default operation protects the kernel from
                user space attacks.

                on   - unconditionally enable, implies
                       spectre_v2_user=on
                off  - unconditionally disable, implies
                       spectre_v2_user=off
                auto - kernel detects whether your CPU model is
                       vulnerable

                Selecting 'on' will, and 'auto' may, choose a
                mitigation method at run time according to the
                CPU, the available microcode, the setting of the
                CONFIG_MITIGATION_RETPOLINE configuration option,
                and the compiler with which the kernel was built.

                Selecting 'on' will also enable the mitigation
                against user space to user space task attacks.
                Selecting specific mitigation does not force enable
                user mitigations.

                Selecting 'off' will disable both the kernel and
                the user space protections.

                Specific mitigations can also be selected manually:

                retpoline         - replace indirect branches
                retpoline,generic - Retpolines
                retpoline,lfence  - LFENCE; indirect branch
                retpoline,amd     - alias for retpoline,lfence
                eibrs             - Enhanced/Auto IBRS
                eibrs,retpoline   - Enhanced/Auto IBRS + Retpolines
                eibrs,lfence      - Enhanced/Auto IBRS + LFENCE
                ibrs              - use IBRS to protect kernel

                Not specifying this option is equivalent to
                spectre_v2=auto.
```
