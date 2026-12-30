---
title: "The kernel's command-line parameters: clocksource="
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/kernel-parameters.html#:~:text=clocksource%3D,-Override"
license: "GPL-2.0-only"
part_of: "admin-guide/kernel-parameters.md"
---

# The kernel's command-line parameters: clocksource=

```
clocksource=    Override the default clocksource
                Format: <string>
                Override the default clocksource and use the clocksource
                with the name specified.
                Some clocksource names to choose from, depending on
                the platform:
                [all] jiffies (this is the base, fallback clocksource)
                [ACPI] acpi_pm
                [ARM] imx_timer1,OSTS,netx_timer,mpu_timer2,
                        pxa_timer,timer3,32k_counter,timer0_1
                [X86-32] pit,hpet,tsc;
                        scx200_hrt on Geode; cyclone on IBM x440
                [MIPS] MIPS
                [PARISC] cr16
                [S390] tod
                [SH] SuperH
                [SPARC64] tick
                [X86-64] hpet,tsc
```
