---
title: "The kernel's command-line parameters: reg_file_data_sampling="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=reg_file_data_sampling%3D,-%5BX86%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: reg_file_data_sampling=

```
reg_file_data_sampling=
                [X86] Controls mitigation for Register File Data
                Sampling (RFDS) vulnerability. RFDS is a CPU
                vulnerability which may allow userspace to infer
                kernel data values previously stored in floating point
                registers, vector registers, or integer registers.
                RFDS only affects Intel Atom processors.

                on:     Turns ON the mitigation.
                off:    Turns OFF the mitigation.

                This parameter overrides the compile time default set
                by CONFIG_MITIGATION_RFDS. Mitigation cannot be
                disabled when other VERW based mitigations (like MDS)
                are enabled. In order to disable RFDS mitigation all
                VERW based mitigations need to be disabled.

                For details see:
                Documentation/admin-guide/hw-vuln/reg-file-data-sampling.rst
```
