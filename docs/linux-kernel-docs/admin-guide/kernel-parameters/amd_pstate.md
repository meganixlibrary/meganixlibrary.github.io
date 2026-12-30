---
title: "The kernel's command-line parameters: amd_pstate="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=amd_pstate%3D,-%5BX86%2CEARLY%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: amd_pstate=

```
amd_pstate=     [X86,EARLY]
                disable
                  Do not enable amd_pstate as the default
                  scaling driver for the supported processors
                passive
                  Use amd_pstate with passive mode as a scaling driver.
                  In this mode autonomous selection is disabled.
                  Driver requests a desired performance level and platform
                  tries to match the same performance level if it is
                  satisfied by guaranteed performance level.
                active
                  Use amd_pstate_epp driver instance as the scaling driver,
                  driver provides a hint to the hardware if software wants
                  to bias toward performance (0x0) or energy efficiency (0xff)
                  to the CPPC firmware. then CPPC power algorithm will
                  calculate the runtime workload and adjust the realtime cores
                  frequency.
                guided
                  Activate guided autonomous mode. Driver requests minimum and
                  maximum performance level and the platform autonomously
                  selects a performance level in this range and appropriate
                  to the current workload.
```
