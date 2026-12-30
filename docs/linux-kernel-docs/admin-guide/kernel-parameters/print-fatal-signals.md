---
title: "The kernel's command-line parameters: print-fatal-signals="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=print%2Dfatal%2Dsignals%3D,-%5BKNL%5D"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: print-fatal-signals=

```
print-fatal-signals=
                [KNL] debug: print fatal signals

                If enabled, warn about various signal handling
                related application anomalies: too many signals,
                too many POSIX.1 timers, fatal signals causing a
                coredump - etc.

                If you hit the warning due to signal overflow,
                you might want to try "ulimit -i unlimited".

                default: off.
```
