---
title: "Linux allocated devices (4.x+ version): 53 char: BDM interface for remote debugging MC683xx microcontrollers"
source: "linux-kernel-docs"
url: "https://www.kernel.org/doc/html/v6.18/admin-guide/devices.html#:~:text=53%20char,-BDM"
license: "GPL-2.0-only"
part_of: "admin-guide/devices.md"
---

# Linux allocated devices (4.x+ version): 53 char: BDM interface for remote debugging MC683xx microcontrollers

```
53 char       BDM interface for remote debugging MC683xx microcontrollers
                0 = /dev/pd_bdm0      PD BDM interface on lp0
                1 = /dev/pd_bdm1      PD BDM interface on lp1
                2 = /dev/pd_bdm2      PD BDM interface on lp2
                4 = /dev/icd_bdm0     ICD BDM interface on lp0
                5 = /dev/icd_bdm1     ICD BDM interface on lp1
                6 = /dev/icd_bdm2     ICD BDM interface on lp2

              This device is used for the interfacing to the MC683xx
              microcontrollers via Background Debug Mode by use of a
              Parallel Port interface. PD is the Motorola Public
              Domain Interface and ICD is the commercial interface
              by P&E.
```
