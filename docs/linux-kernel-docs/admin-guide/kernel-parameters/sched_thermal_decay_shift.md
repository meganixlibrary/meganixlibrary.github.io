---
title: "The kernel's command-line parameters: sched_thermal_decay_shift="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=sched_thermal_decay_shift%3D,-%5BDeprecated%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: sched_thermal_decay_shift=

```
sched_thermal_decay_shift=
                [Deprecated]
                [KNL, SMP] Set a decay shift for scheduler thermal
                pressure signal. Thermal pressure signal follows the
                default decay period of other scheduler pelt
                signals(usually 32 ms but configurable). Setting
                sched_thermal_decay_shift will left shift the decay
                period for the thermal pressure signal by the shift
                value.
                i.e. with the default pelt decay period of 32 ms
                sched_thermal_decay_shift   thermal pressure decay pr
                        1                       64 ms
                        2                       128 ms
                and so on.
                Format: integer between 0 and 10
                Default is 0.
```
